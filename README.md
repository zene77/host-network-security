# Host & Network Security Architecture 

Laboratorio práctico y documentación técnica sobre protección de sistemas operativos *host*, gestión de actualizaciones y *firmware*, cifrado y segmentación de red (perímetro, *firewall*, DMZ, red interna y *air gap*).

## Objetivos del proyecto
- Diseñar una arquitectura de red segmentada con criterios de defensa en profundidad y contención de amenazas.
- Aplicar y documentar buenas prácticas de *hardening* en sistemas *host* (parches, copias de seguridad, contraseñas robustas, *logs* y cortafuegos).
- Establecer un procedimiento seguro para actualizar el *firmware* en dispositivos de red y hardware.
- Automatizar una auditoría de lectura (no invasiva) del estado de seguridad de un equipo Linux/WSL.

## Contenido
- `docs/network-architecture.md`: diseño de zonas (Internet, Firewall, DMZ, Red interna, Air Gap), matriz de flujos y uso de cifrado asimétrico.
- `docs/host-hardening-checklist.md`: lista de verificación para *host* y justificación de controles.
- `docs/firmware-update-sop.md`: procedimiento estándar para actualizaciones de *firmware*.
- `scripts/audit_host.py`: script en Python para revisar parámetros básicos del sistema y exportar un informe.