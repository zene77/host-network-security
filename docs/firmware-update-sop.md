# Procedimiento estándar para actualizaciones de firmware (SOP)

Este procedimiento define los pasos seguros para mantener actualizado el *firmware* de dispositivos de red y hardware (como *routers*, conmutadores e impresoras), corrigiendo vulnerabilidades y errores conocidos y evitando interrupciones o bloqueos del equipo.

## Alcance
- Dispositivos de red y periféricos conectados: *routers*, puntos de acceso, conmutadores (*switches*) e impresoras de red.
- Equipos donde las actualizaciones de *firmware* son frecuentes para aplicar parches de seguridad necesarios y mejorar la estabilidad.

## Preparación previa
1. **Identificar modelo y versión actual:** anotar el modelo exacto, revisión de hardware y versión de *firmware* instalada.
2. **Evaluar la necesidad del cambio:** confirmar si la actualización corrige vulnerabilidades de seguridad, fallos críticos o problemas de estabilidad necesarios en el entorno.
3. **Respaldar configuración y datos:** exportar una copia de seguridad de la configuración actual del dispositivo antes de iniciar el proceso.
4. **Descargar desde fuente oficial:** obtener el paquete de *firmware* únicamente desde el sitio oficial del fabricante y verificar su integridad (por ejemplo, mediante *checksum* o firma digital) si está disponible.
5. **Garantizar alimentación estable:** asegurar energía continua y evitar cortes eléctricos o desconexiones mientras el dispositivo escribe en memoria.

## Ejecución de la actualización
1. Acceder a la interfaz de administración desde una conexión segura y de confianza (preferiblemente cableada y no desde redes públicas o sin cifrar).
2. Subir e instalar la imagen de *firmware* siguiendo las instrucciones exactas del fabricante.
3. Esperar a que el dispositivo complete la instalación y se reinicie automáticamente sin interrumpirlo.

## Verificación posterior
1. Comprobar que el dispositivo arranca con normalidad y muestra la nueva versión de *firmware* instalada.
2. Validar la conectividad de red, el acceso a servicios y que las reglas o configuraciones de seguridad se mantienen intactas.
3. Verificar o actualizar las contraseñas administrativas (eliminando credenciales predeterminadas) y registrar la fecha, el equipo y la versión en la bitácora del laboratorio.

---

## Ejemplos prácticos por escenario de administración

### 1. Router de operador (ISP) en entorno doméstico

![Topología perimetral en router doméstico: WAN, Firewall y Red Local](assets/digi-2.png)

- **Gestión del firmware:** controlada y desplegada de forma remota por el proveedor de Internet (ISP). No se deben cargar imágenes genéricas de forma manual sobre equipos cedidos por la operadora.
- **Control del usuario:** supervisión básica de topología (`WAN → Firewall → Red local`), cortafuegos perimetral y dispositivos conectados en LAN y WLAN.

### 2. Router autogestionado (pequeña oficina / SOHO)

![Acceso administrativo local con contraseña robusta](assets/3a.png)

![Verificación de versión de firmware y menú de administración](assets/3c.png)

- **Autenticación y acceso:** acceso directo a la puerta de enlace (`192.168.1.1`) utilizando credenciales administrativas robustas (evitando contraseñas por defecto). En entornos profesionales se recomienda habilitar acceso cifrado (**HTTPS**) y deshabilitar la administración remota desde Internet.
- **Respaldo y actualización:** antes de actualizar desde `Administration > Router Update`, exportar la configuración mediante `Backup Settings`.
- **Verificación post-actualización:** confirmar en `Router Information` que la versión de *firmware* (`V1.0.12.120_2.0.83`) coincide con la publicada por el fabricante y revisar los registros (`Logs`).

### 3. Diferencias en entornos empresariales

En redes corporativas de mayor escala, la administración de dispositivos de borde sustituye el flujo manual de un router SOHO por controles centralizados:

| Aspecto | Router autogestionado (`3a_2.png` / `3c_2.png`) | Infraestructura empresarial |
| :--- | :--- | :--- |
| **Protocolo de gestión** | Interfaz web local (HTTP/HTTPS). | HTTPS estricto, SSH o consolas/controladores centralizados. |
| **Control de acceso** | Cuenta administrativa única con contraseña robusta. | Autenticación centralizada (RADIUS/TACACS+/SSO) con roles (RBAC). |
| **Despliegue de firmware** | Descarga y verificación manual equipo por equipo. | Despliegue programado en ventanas de mantenimiento con validación previa. |
| **Auditoría y logs** | Consulta local en la interfaz del dispositivo (`Logs`). | Envío continuo de eventos a un servidor Syslog o SIEM corporativo. |