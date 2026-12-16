# Lista de verificación para el hardening de sistemas host

Este documento recoge los controles esenciales para proteger un sistema operativo *host* antes de integrarlo o configurarlo dentro del resto de la red, evitando que vulnerabilidades locales comprometan la infraestructura.

## Controles clave del sistema host

- **Actualizaciones y parches periódicos:** instalar parches de seguridad a medida que estén disponibles, sin dejar que se acumulen ni limitarse solo a cambios mayores o a una sola aplicación.
- **Copias de seguridad frecuentes:** mantener respaldos periódicos en ubicaciones adecuadas para evitar la pérdida de datos críticos necesarios para operar el equipo o recuperar información ante fallos o ataques.
- **Política de contraseñas robustas:** exigir contraseñas largas y complejas (combinando mayúsculas, minúsculas, números y símbolos) y eliminar credenciales predeterminadas o genéricas.
- **Registro de eventos y auditoría (*logs*):** habilitar y revisar registros detallados de actividad (inicios de sesión, privilegios, servicios y errores) para detectar anomalías y reconstruir incidentes de seguridad.
- **Cortafuegos de *host* y mínimo privilegio:** mantener activo el cortafuegos del sistema operativo ajustado al perfil de red y limitar cuentas administrativas y servicios innecesarios.

## Checklist de verificación

| Control | Estado esperado | Verificación práctica |
| :--- | :--- | :--- |
| Parches del SO y aplicaciones | Al día | Comprobar gestor de paquetes o actualizaciones pendientes |
| Copias de seguridad | Programadas y probadas | Verificar última copia exitosa y ruta/destino |
| Autenticación y contraseñas | Compleja y sin defaults | Revisar cuentas activas, privilegios y política de acceso |
| Registro de eventos (*logs*) | Activo y consultable | Confirmar registros de sistema y autenticación operativos |
| Cortafuegos del *host* | Activado | Revisar estado del cortafuegos y reglas de entrada/salida |

## Orden recomendado de aplicación

1. Aplicar actualizaciones y parches de seguridad disponibles.
2. Verificar o configurar el cortafuegos del *host* y desactivar servicios no requeridos.
3. Ajustar cuentas, privilegios y contraseñas robustas.
4. Confirmar el registro de eventos y la rutina de copias de seguridad.
5. Conectar o validar el *host* dentro de su segmento de red asignado.

---

## Configuración del Firewall de Windows Defender (Host Windows)

El **Firewall de Windows Defender** filtra el tráfico de red entrante y saliente del equipo (*host*), bloqueando por defecto conexiones entrantes no solicitadas y permitiendo únicamente el tráfico iniciado por el usuario o por aplicaciones expresamente autorizadas.

Ruta de configuración: `Panel de control > Sistema y seguridad > Firewall de Windows Defender > Personalizar configuración`

### 1. Escenario doméstico (particulares)

![Configuración recomendada del Firewall de Windows Defender para uso doméstico](assets/111.png)

- **Estado del cortafuegos:** **Activado** tanto en red privada como en red pública.
- **Bloqueo total de entrantes:** **Desmarcado** en ambos perfiles. Bloquea las conexiones entrantes no solicitadas, pero permite el funcionamiento normal de impresoras en red, carpetas compartidas y herramientas locales de desarrollo.
- **Notificaciones:** **Activadas** para que el usuario pueda decidir si autoriza o bloquea aplicaciones nuevas cuando soliciten acceso de red.
- **Verificación:** comprobar en `Configuración > Red e internet` que la red del hogar está asignada al perfil de **Red privada**.

### 2. Escenario empresarial (entornos corporativos y puestos restringidos)

![Configuración restrictiva del Firewall de Windows Defender para entornos empresariales](assets/2a.png)

- **Estado del cortafuegos:** **Activado** en todos los perfiles disponibles (dominio, red privada y red pública).
- **Bloqueo total de entrantes (`Block all incoming connections, including those in the list of allowed apps`):** **Marcado** en redes donde el puesto no deba aceptar ninguna conexión entrante local ni siquiera de aplicaciones previamente permitidas (por ejemplo, estaciones aisladas, puestos de atención o equipos bajo políticas estrictas de cero confianza).
- **Notificaciones y control:** en entornos corporativos este ajuste suele aplicarse y bloquearse mediante **Directivas de Grupo (GPO)** o **Intune / MDM**, centralizando los eventos y alertas en sistemas de registro (SIEM) en lugar de dejar las excepciones en manos del usuario final.
- **Precaución operativa:** antes de activar el bloqueo total de conexiones entrantes en equipos empresariales, validar que no interrumpa agentes de gestión, monitorización, impresión en red o acceso remoto autorizado.

### 3. Comparativa rápida: particulares vs. empresas

| Criterio | Uso doméstico (`111.png`) | Entorno empresarial (`2a.png`) |
| :--- | :--- | :--- |
| **Estado del cortafuegos** | Activado en red privada y pública. | Activado en dominio, red privada y pública. |
| **Bloqueo total de entrantes** | Desmarcado para permitir uso normal de red local. | Marcado en perfiles restringidos o gestionado según rol del puesto. |
| **Gestión de reglas** | Manual por el usuario en el Panel de control. | Centralizada mediante GPO, Intune/MDM o EDR corporativo. |
| **Notificaciones** | Activas en pantalla para el usuario. | Supervisadas de forma centralizada para evitar excepciones no autorizadas. |

### 4. Nota sobre entornos WSL2

En distribuciones Linux ejecutadas bajo **WSL2** sobre Windows, la pila de red y el filtrado perimetral recaen en el *host* Windows (Windows Defender Firewall). Por ello, mantener `ufw` inactivo dentro de WSL2 es un comportamiento esperado y documentado en las auditorías locales, reservando la activación de `ufw` para máquinas virtuales independientes o instalaciones Linux nativas.