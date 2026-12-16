# Arquitectura de red segmentada

Este documento define la segmentación lógica y física del laboratorio para aplicar defensa en profundidad, reducir la superficie de ataque y contener posibles incidentes.

## Diagrama de topología

```text
[Usuarios externos] ---> [Internet] ---> [Firewall perimetral]
                                               |
                         +---------------------+---------------------+
                         |                                           |
                         v                                           v
                  +--------------+                          +--------------+
                  |     DMZ      |                          |  Red interna |
                  | - Servidor   |                          | - Usuarios   |
                  |   web        |                          |   internos   |
                  | - BD externa |                          | - BD interna |
                  +--------------+                          +--------------+

        [Estación Air Gap]  (Sin conexión física ni inalámbrica a la red)
```

## Ubicación de activos y justificación

- **Usuarios internos y base de datos interna en la Red interna:** quedan protegidos tras el *firewall* para resguardar la información confidencial de la organización y evitar exposición innecesaria frente a amenazas externas.
- **Base de datos externa y servicios expuestos en la DMZ:** actúan como zona de búfer o contención. Permiten el acceso controlado desde el exterior sin dar paso directo a la red interna si un servicio de la DMZ resulta comprometido.
- **Nodo en Air Gap:** se mantiene completamente aislado de otras redes e Internet para minimizar el acceso no autorizado, la exfiltración de datos y la propagación de *malware*.

## Referencia visual por segmento

### Red interna (Base de datos interna)

![Ubicación de la base de datos interna dentro de la red interna tras el firewall](assets/4g1.png)

### Zona desmilitarizada / DMZ (Base de datos externa)

![Ubicación de la base de datos externa dentro de la zona DMZ](assets/4c1.png)

### Aislamiento físico / Air gap

![Equipo con aislamiento físico o air gap fuera del enlace de red](assets/4aa1.png)

## Matriz de flujos y control de acceso

| Origen | Destino | Política esperada | Criterio de seguridad |
| :--- | :--- | :--- | :--- |
| Usuarios externos / Internet | DMZ (servicios públicos) | Permitido (restringido) | Solo puertos y protocolos necesarios, filtrados por el *firewall*. |
| DMZ | Red interna | Denegado por defecto | Evita que un compromiso en la DMZ permita pivotar hacia datos internos. |
| Red interna | DMZ / Internet | Controlado / Filtrado | Acceso supervisado bajo principio de mínimo privilegio y registro de eventos. |
| Estación Air Gap | Red interna / Internet | Bloqueado (aislamiento físico) | Sin interfaces de red activas conectadas a la infraestructura. |

## Cifrado en las comunicaciones

- **Cifrado asimétrico:** emplea un par de claves matemáticamente vinculadas (**clave pública** y **clave privada**). Garantiza que solo el destinatario legítimo que posee la clave privada correspondiente pueda descifrar la información dirigida a él, además de aportar autenticación o firma digital.
- **Uso combinado en red:** en protocolos de transporte seguro suele combinarse con cifrado simétrico para aprovechar la seguridad del intercambio/autenticación asimétrica y el rendimiento del cifrado simétrico en el flujo continuo de datos.

## Conclusión

- Diseño de una red segura mediante segmentación para reforzar la defensa y reducir el riesgo.
- Aplicación de buenas prácticas del sector en la protección de un dispositivo *host* Windows para elevar la seguridad del sistema.
- Protección del *host* Windows configurando su *firewall*, actualizando el *firmware* del *router* de red y ajustando otros componentes de red para mejorar la seguridad de los entornos evaluados.