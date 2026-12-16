import json
import os
import platform
import shutil
import stat
import subprocess
from datetime import datetime, timezone


def is_wsl2() -> bool:
    """Detecta si el kernel corresponde a Microsoft WSL2."""
    release = platform.release().lower()
    return "microsoft-standard-wsl2" in release or "wsl2" in release


def run_cmd(cmd: list[str], timeout: int = 6) -> dict[str, object]:
    """Ejecuta un comando de solo lectura y devuelve estado y salida acotada."""
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        stdout = (proc.stdout or "").strip()
        stderr = (proc.stderr or "").strip()
        lines = stdout.splitlines() if stdout else []
        return {
            "command": " ".join(cmd),
            "return_code": proc.returncode,
            "line_count": len(lines),
            "preview": "\n".join(lines[:30]) if lines else (stderr or "Sin salida"),
        }
    except FileNotFoundError:
        return {
            "command": " ".join(cmd),
            "return_code": None,
            "line_count": 0,
            "preview": "Comando no disponible en este entorno",
        }
    except Exception as exc:
        return {
            "command": " ".join(cmd),
            "return_code": None,
            "line_count": 0,
            "preview": f"Error: {exc}",
        }


def check_ufw() -> dict[str, object]:
    """Comprueba el estado de UFW e identifica si falta privilegio de root."""
    result = run_cmd(["ufw", "status"])
    preview = str(result.get("preview", ""))
    if "need to be root" in preview.lower():
        result["status_note"] = "Requiere privilegios de root para consultar UFW"
    else:
        result["status_note"] = "Consultado correctamente"
    return result


def check_ports() -> dict[str, object]:
    """Revisa puertos en escucha usando ss o netstat como alternativa."""
    if shutil.which("ss"):
        return run_cmd(["ss", "-tulnp"])
    if shutil.which("netstat"):
        return run_cmd(["netstat", "-tulnp"])
    return {
        "command": "ss / netstat",
        "return_code": None,
        "line_count": 0,
        "preview": "No se encontró ni 'ss' ni 'netstat'",
    }


def check_logs() -> dict[str, object]:
    """Comprueba disponibilidad de registros del sistema y autenticación."""
    log_files = [
        "/var/log/auth.log",
        "/var/log/syslog",
        "/var/log/kern.log",
    ]
    existing_files = [path for path in log_files if os.path.exists(path)]

    if is_wsl2() and not shutil.which("systemctl"):
        journal_status = "No aplica por defecto en WSL2 sin systemd activo"
    else:
        journal_cmd = run_cmd(["systemctl", "is-active", "systemd-journald"])
        raw_journal = str(journal_cmd.get("preview", ""))
        if is_wsl2() and "not been booted with systemd" in raw_journal.lower():
            journal_status = "WSL2 sin systemd como PID 1 (comportamiento esperado)"
        else:
            journal_status = raw_journal

    recent_auth = (
        run_cmd(["tail", "-n", "15", "/var/log/auth.log"])
        if os.access("/var/log/auth.log", os.R_OK)
        else {"preview": "No legible o inexistente en este entorno"}
    )

    return {
        "log_files_present": existing_files,
        "systemd_journald_status": journal_status,
        "recent_auth_log_sample": recent_auth["preview"],
    }


def check_updates() -> dict[str, object]:
    """Comprueba si existe 'apt' para listar posibles actualizaciones sin instalar."""
    if shutil.which("apt"):
        return run_cmd(["apt", "list", "--upgradable"], timeout=10)
    return {
        "command": "apt list --upgradable",
        "return_code": None,
        "line_count": 0,
        "preview": "Gestor 'apt' no disponible en este sistema",
    }


def check_users() -> dict[str, object]:
    """Analiza /etc/passwd para identificar cuentas con shell interactiva."""
    passwd_path = "/etc/passwd"
    if not os.access(passwd_path, os.R_OK):
        return {"status": "No legible o inexistente"}

    inactive_shells = {
        "/usr/sbin/nologin",
        "/bin/false",
        "/usr/sbin/false",
        "",
    }
    interactive_users = []
    total_accounts = 0

    try:
        with open(passwd_path, "r", encoding="utf-8", errors="replace") as f:
            for line in f:
                parts = line.strip().split(":")
                if len(parts) < 7:
                    continue
                total_accounts += 1
                username, _, uid, gid, _, home, shell = parts
                if shell not in inactive_shells:
                    interactive_users.append(
                        {
                            "user": username,
                            "uid": uid,
                            "gid": gid,
                            "home": home,
                            "shell": shell,
                        }
                    )
        return {
            "total_accounts": total_accounts,
            "interactive_shell_count": len(interactive_users),
            "interactive_users": interactive_users,
        }
    except Exception as exc:
        return {"status": f"Error al leer /etc/passwd: {exc}"}


def check_sensitive_files() -> list[dict[str, object]]:
    """Comprueba existencia, permisos en octal y propietario de archivos clave."""
    targets = [
        "/etc/passwd",
        "/etc/shadow",
        "/etc/group",
        "/etc/sudoers",
    ]
    results = []

    for path in targets:
        if not os.path.exists(path):
            results.append({"path": path, "exists": False})
            continue
        try:
            st = os.stat(path)
            mode_octal = oct(stat.S_IMODE(st.st_mode))
            world_writable = bool(st.st_mode & stat.S_IWOTH)
            results.append(
                {
                    "path": path,
                    "exists": True,
                    "octal_permissions": mode_octal,
                    "uid": st.st_uid,
                    "gid": st.st_gid,
                    "world_writable": world_writable,
                }
            )
        except PermissionError:
            results.append(
                {
                    "path": path,
                    "exists": True,
                    "status": "Permiso denegado para stat",
                }
            )
        except Exception as exc:
            results.append(
                {
                    "path": path,
                    "exists": True,
                    "status": f"Error: {exc}",
                }
            )

    return results


def main() -> None:
    wsl2_flag = is_wsl2()
    disk = shutil.disk_usage("/")
    ufw_info = check_ufw()
    ports_info = check_ports()
    logs_info = check_logs()
    updates_info = check_updates()
    users_info = check_users()
    sensitive_files_info = check_sensitive_files()

    report = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "hostname": platform.node(),
        "os": f"{platform.system()} {platform.release()}",
        "is_wsl2": wsl2_flag,
        "architecture": platform.machine(),
        "user": os.environ.get("USER", "desconocido"),
        "disk_free_gb": round(disk.free / (1024**3), 2),
        "ufw": ufw_info,
        "listening_ports": ports_info,
        "logs_audit": logs_info,
        "updates_check": updates_info,
        "users_audit": users_info,
        "sensitive_files": sensitive_files_info,
    }

    os.makedirs("reports", exist_ok=True)
    report_path = os.path.join("reports", "host_audit.json")
    with open(report_path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)

    print("=== Resumen de auditoría de host ===")
    print(f"Equipo: {report['hostname']} ({report['os']}) | WSL2: {wsl2_flag}")
    print(f"Usuario: {report['user']} | Disco libre (/): {report['disk_free_gb']} GB")
    print(f"UFW: {ufw_info['status_note']} -> {ufw_info['preview']}")
    print(f"Líneas en puertos/sockets: {ports_info['line_count']}")
    print(f"journald: {logs_info['systemd_journald_status']}")
    if "interactive_shell_count" in users_info:
        print(f"Cuentas con shell interactiva: {users_info['interactive_shell_count']}")
    print(f"Informe guardado en: {report_path}")


if __name__ == "__main__":
    main()