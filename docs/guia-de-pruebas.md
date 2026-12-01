# Guía de pruebas completa de Origin Link

Esta guía permite que una persona que no conoce el sistema compruebe **todas sus funciones** de principio a fin, siguiendo los pasos y escribiendo los datos tal como aparecen. Cubre las 25 historias de usuario y las 14 correcciones de las entrevistas de validación.

**Cómo usarla:** sigue las secciones en orden (cada una usa datos de la anterior). En cada paso, compara lo que ves con la columna *Resultado esperado* y marca la casilla. Al final hay una lista de cierre y una plantilla para reportar fallas.

---

## 0. Preparación

| Qué necesitas | Detalle |
|---|---|
| Dirección de la aplicación | La URL de producción del frontend (la del hosting de Firebase). Se escribe `<URL>` en esta guía |
| Navegador | Chrome o Edge actualizado. Además, una **ventana de incógnito** (la usarás para tener dos sesiones a la vez) |
| Archivos de prueba | Están en la carpeta [`docs/pruebas/`](pruebas/): `consumo-3-semanas.csv`, `consumo-8-semanas.csv`, `consumo-40-semanas.csv`, `consumo-con-errores.csv`, `consumo-sin-columnas.csv`. Para los documentos del lote usa cualquier PDF pequeño (menos de 5 MB) y, para los casos de error, un archivo `.exe` o `.zip` cualquiera y un archivo de más de 5 MB |
| Correos | Usa correos que no estén registrados. Si ya usaste los de esta guía, cámbialos añadiendo un número (por ejemplo `tostadora.prueba2@correo.com`) |
| Dos sesiones | **Ventana normal = tostadora. Ventana de incógnito = cooperativa.** Así no tienes que cerrar sesión cada vez |

**Datos que se usan en toda la guía** (cópialos tal cual):

| Dato | Valor |
|---|---|
| Tostadora: empresa | `Tostaduría Prueba SAC` |
| Tostadora: RUC | `20123456789` |
| Tostadora: responsable | `Marta Quispe` |
| Tostadora: correo | `tostadora.prueba@correo.com` |
| Contraseña de ambas cuentas | `Prueba2026!` |
| Cooperativa: nombre | `Cooperativa Valle Verde` |
| Cooperativa: responsable | `Luis Paredes` |
| Cooperativa: correo | `coop.prueba@correo.com` |

> **Cuentas de demostración (opcional).** En la pantalla de entrada hay un desplegable *Probar con datos de demostración* con dos botones (*Entrar como tostadora* y *Entrar como cooperativa*). Solo funciona si en el servidor se cargaron los datos de demostración. Esas cuentas ya traen 60 semanas de consumo, un lote y una compra, y sirven para ver el sistema "lleno" sin hacer toda la guía. **Esta guía parte de cuentas nuevas** para probar también los registros y los estados vacíos.

---

## 1. Registro y acceso de la tostadora (HU-01, HU-02, HU-04)

| # | Acción | Datos | Resultado esperado | ✔ |
|---|---|---|---|---|
| 1.1 | Abre `<URL>`. Revisa la pantalla de entrada | — | Aparece "Entra a tu espacio" con correo, contraseña, el botón *Iniciar sesión*, el enlace *Registrar una tostadora* y el aviso "¿Eres cooperativa o productor? Tu cuenta se crea con el enlace de invitación…" | ☐ |
| 1.2 | Pulsa *Registrar una tostadora* | — | El formulario cambia a "Registrar tostadora" y pide nombre de la organización, tu nombre, correo y contraseña | ☐ |
| 1.3 | **Prueba de error:** contraseña corta | Organización `Tostaduría Prueba SAC`, nombre `Marta Quispe`, correo `tostadora.prueba@correo.com`, contraseña `abc` | No deja crear la cuenta (pide mínimo 8 caracteres) | ☐ |
| 1.4 | Registro correcto | Los mismos datos con contraseña `Prueba2026!` y pulsa *Crear cuenta* | Entras al sistema. En el menú lateral aparece **TOSTADORA** y el nombre `Tostaduría Prueba SAC`, con las opciones *Resumen, Inventario, Pronóstico, Lotes, Compras, Proveedores* | ☐ |
| 1.5 | Pulsa *Cerrar sesión* | — | Vuelves a la pantalla de entrada | ☐ |
| 1.6 | **Prueba de error:** contraseña incorrecta | Correo `tostadora.prueba@correo.com`, contraseña `Incorrecta1!` | Mensaje de error; no entra | ☐ |
| 1.7 | Inicio de sesión correcto | Correo `tostadora.prueba@correo.com`, contraseña `Prueba2026!` | Entras al *Resumen* | ☐ |
| 1.8 | **Prueba de error:** correo repetido. Cierra sesión, ve a *Registrar una tostadora* y usa el mismo correo | `tostadora.prueba@correo.com` | Mensaje de que el correo ya está registrado | ☐ |
| 1.9 | Recarga la página (F5) estando dentro | — | Sigues con la sesión iniciada | ☐ |

**Estados vacíos (cuenta nueva).** Con la sesión iniciada recorre el menú y confirma que no hay errores, solo mensajes de vacío:

| # | Pantalla | Resultado esperado | ✔ |
|---|---|---|---|
| 1.10 | *Resumen* | Muestra "Sin historial" y "Sin alertas pendientes" (o equivalente), sin pantallas rotas | ☐ |
| 1.11 | *Pronóstico* | Indica que no hay historial para pronosticar | ☐ |
| 1.12 | *Lotes* | Sin lotes | ☐ |
| 1.13 | *Compras* | "No hay compras con este estado." | ☐ |
| 1.14 | *Inventario* | Sin existencias ni movimientos | ☐ |

---

## 2. Directorio de proveedores (HU-05)

En la ventana normal (tostadora), menú **Proveedores**.

| # | Acción | Datos | Resultado esperado | ✔ |
|---|---|---|---|---|
| 2.1 | Pulsa *Registrar proveedor* | — | Se abre el formulario con Nombre del proveedor, Región de origen, Persona de contacto, Correo de contacto y Teléfono | ☐ |
| 2.2 | **Prueba de error:** nombre vacío o solo espacios | Nombre: tres espacios | No permite guardar | ☐ |
| 2.3 | **Prueba de error:** correo mal escrito | Correo `sin-arroba` | No permite guardar | ☐ |
| 2.4 | Registra la cooperativa | Nombre `Cooperativa Valle Verde`, Región `Cajamarca`, Contacto `Luis Paredes`, Correo `coop.prueba@correo.com`, Teléfono `987654321` → *Guardar proveedor* | Aparece en "Directorio privado" sin vincular | ☐ |
| 2.5 | Registra una finca sin cuenta | Nombre `Finca Don Pepe`, Región `Junín` (el resto en blanco) | Aparece en el directorio sin vincular | ☐ |
| 2.6 | Abre *Editar contacto* de Finca Don Pepe | Teléfono `912345678` → guardar | El cambio se ve en la ficha | ☐ |
| 2.7 | Mira el cumplimiento de la cooperativa | — | Dice "Sin entregas completadas para calcular el cumplimiento." | ☐ |

---

## 3. Invitación y aprobación del comprador (HU-03, HU-06, HU-07, corrección A1)

Aquí se usan las **dos ventanas**: tostadora (normal) y cooperativa (incógnito).

> **Cómo se registra una cooperativa.** No hay un botón de registro abierto para cooperativas: se unen **solo por invitación** de una tostadora (HU-03). La tostadora registra al proveedor en *Proveedores*, pulsa *Invitar proveedor* y le envía el enlace. La cooperativa abre el enlace y crea su cuenta (o acepta con su cuenta si ya la tiene). Después la cooperativa aprueba o rechaza al comprador (corrección A1). Por eso esta sección empieza en la tostadora.

| # | Ventana | Acción | Datos | Resultado esperado | ✔ |
|---|---|---|---|---|---|
| 3.1 | Tostadora | En *Proveedores*, en la tarjeta de `Cooperativa Valle Verde`, pulsa *Invitar proveedor* | — | Aparece "Enlace vigente hasta el …" con un enlace y el botón *Copiar enlace* | ☐ |
| 3.2 | Tostadora | Pulsa *Copiar enlace* | — | Mensaje "Enlace copiado." | ☐ |
| 3.3 | Tostadora | Intenta invitar otra vez | — | No hay un segundo botón de invitar mientras la invitación está vigente | ☐ |
| 3.4 | Incógnito | Pega el enlace en la barra de direcciones | — | Pantalla "Vincular mi cooperativa" con el texto "Tostaduría Prueba SAC invita a Cooperativa Valle Verde a compartir su catálogo." | ☐ |
| 3.5 | Incógnito | **Prueba de error:** modifica el enlace (cambia una letra del token) | — | "Invitación no válida o vencida" | ☐ |
| 3.6 | Incógnito | Vuelve al enlace correcto y pulsa *Crear cuenta de cooperativa* | — | Aparecen Nombre de la organización (ya escrito), Tu nombre, Correo y Contraseña | ☐ |
| 3.7 | Incógnito | Completa y pulsa *Crear cuenta y aceptar* | Tu nombre `Luis Paredes`, correo `coop.prueba@correo.com`, contraseña `Prueba2026!` | Entras como **PROVEEDOR** (menú *Vínculos y pedidos, Mis lotes, Publicar lote*) | ☐ |
| 3.8 | Incógnito | En *Vínculos y pedidos* mira el panel de solicitudes | — | "Solicitudes de compradores por aprobar (1)" con la tostadora y sus datos de contacto, y los botones *Aprobar comprador* y *Rechazar* | ☐ |
| 3.9 | Tostadora | Actualiza *Proveedores* (F5) | — | La cooperativa figura como **Pendiente de aprobación** y dice "El proveedor aceptó. Podrás ver sus lotes y comprar cuando apruebe tu solicitud." No hay botón de invitar | ☐ |
| 3.10 | Tostadora | Entra a *Lotes* | — | Aún no ve lotes de la cooperativa | ☐ |
| 3.11 | Incógnito | **Prueba de regla:** entra a *Publicar lote* e intenta publicar cualquier lote | — | El sistema no permite publicar mientras el comprador está pendiente (la publicación requiere un vínculo aprobado) | ☐ |
| 3.12 | Incógnito | Pulsa *Aprobar comprador* | — | La tostadora pasa a "Tostadoras vinculadas (1)" y el panel de solicitudes queda vacío | ☐ |
| 3.13 | Tostadora | F5 en *Proveedores* | — | La cooperativa figura como **Vinculado** | ☐ |
| 3.14 | Tostadora | **Prueba de regla:** reutiliza el enlace antiguo en una tercera ventana | — | No permite aceptar de nuevo (invitación usada) | ☐ |

**Opcional — flujo de rechazo.** Crea una segunda tostadora (`Tostaduría Rechazo`, correo `tostadora.rechazo@correo.com`), regístrale el proveedor `Cooperativa Valle Verde` (correo `coop.prueba@correo.com`) y genera su enlace de invitación. Con la sesión de la cooperativa abierta, entra a ese enlace y pulsa *Aceptar invitación con mi cuenta actual*. En *Vínculos y pedidos* pulsa **Rechazar**. Esperado: la solicitud desaparece, la segunda tostadora ve al proveedor como *sin vincular* y puede volver a invitar. La primera tostadora no se ve afectada.

---

## 4. Publicar lotes (HU-08, HU-09, HU-10; correcciones Á1 a Á5, J1, J3)

Ventana **incógnito (cooperativa)**. Menú *Publicar lote*.

### 4.1 Lote 1 en soles

El formulario tiene cuatro bloques: *Origen*, *Identificación y escala*, *Calidad declarada* y *Condiciones de venta*.

| Bloque | Campo | Valor |
|---|---|---|
| Origen | Región de origen | `Cajamarca` |
| Origen | Zona o localidad | `Jaén` |
| Origen | Parcela o finca | `Finca El Mirador` |
| Origen | Altitud (m s. n. m.) | `1650` |
| Origen | Variedad | `Caturra` (la lista solo sugiere; se puede escribir otra) |
| Origen | Proceso | `Lavado` |
| Origen | Año de cosecha | `2026` |
| Identificación | Código del lote | `VV-2026-01` |
| Identificación | Código del proveedor | `PE-VV` |
| Identificación | Escala del lote | `Lote grande` |
| Calidad | Puntaje de cata | `86.5` |
| Calidad | Humedad (%) | `10.8` |
| Calidad | Actividad de agua | `0.55` |
| Calidad | Densidad | `720` con unidad `g/L` |
| Condiciones | Moneda del precio | `Soles (PEN)` |
| Condiciones | Presentación: kg por saco | `46` |
| Condiciones | Precio por kg | `28.50` |
| Condiciones | Disponibilidad (kg) | `300` |
| Condiciones | Pedido mínimo (kg) | `30` |
| Condiciones | Plazo de entrega (días) | `10` |
| Condiciones | Ficha de muestra o evaluación | `Notas a panela y cacao; 84 puntos declarados` |

| # | Acción | Resultado esperado | ✔ |
|---|---|---|---|
| 4.1.1 | **Pruebas de error (una por una, sin guardar):** código del proveedor `PERU-MC`; proceso `Otro` sin detalle; densidad `720` sin unidad; humedad `120` | Cada una es rechazada con un mensaje o con el límite del campo (código con dos letras, guion y siglas; el detalle es obligatorio con «Otro»; la unidad es obligatoria con densidad; la humedad va de 0 a 100) | ☐ |
| 4.1.2 | Corrige y pulsa *Publicar para tostadoras vinculadas* | El lote aparece en *Mis lotes* con código `VV-2026-01` | ☐ |
| 4.1.3 | Abre el lote (*Ficha y compra*) | La ficha muestra Origen (Cajamarca · Jaén · Finca El Mirador), altitud, variedad, proceso, cosecha, código del proveedor `PE-VV`, escala `Lote grande`, calidad declarada, presentación en sacos de 46 kg, precio, disponibilidad, mínimo y plazo | ☐ |
| 4.1.4 | En *Mis lotes* busca `PE-VV`, luego `Jaén`, luego `Mirador` | El lote aparece con cada búsqueda | ☐ |
| 4.1.5 | Cambia filtros de proceso y de disponibilidad | La lista se filtra y se restablece con la opción de limpiar filtros | ☐ |

### 4.2 Lote 2 en dólares y con proceso combinado

Publica un segundo lote con estos datos (los no indicados déjalos en blanco):

| Campo | Valor |
|---|---|
| Región / Zona | `Cajamarca` / `San Ignacio` |
| Parcela o finca | `Finca La Esperanza` |
| Altitud | `1750` |
| Variedad | `Gesha` |
| Proceso | `Otro` |
| Detalle del proceso | `Lavado con fermentación anaeróbica de 72 h` |
| Año de cosecha | `2026` |
| Código del lote / del proveedor | `VV-2026-02` / `PE-VV` |
| Escala | `Nanolote` |
| Puntaje de cata | `89` |
| Moneda del precio | `Dólares (USD)` |
| Kg por saco | `69` |
| Precio por kg | `9.00` |
| Disponibilidad / mínimo / plazo | `120` kg / `23` kg / `12` días |

Resultado esperado: se publica; la ficha muestra el precio en dólares (US$) y el detalle del proceso. ☐

### 4.3 Editar disponibilidad (HU-10)

| # | Acción | Resultado esperado | ✔ |
|---|---|---|---|
| 4.3.1 | Abre `VV-2026-01` → *Editar lote y disponibilidad*, cambia Disponibilidad a `250` y guarda | La ficha muestra 250 kg | ☐ |
| 4.3.2 | Vuelve a dejarla en `300` | La ficha muestra 300 kg | ☐ |

### 4.4 La tostadora ve y compara los lotes (HU-09)

Ventana **tostadora**, menú *Lotes*.

| # | Acción | Resultado esperado | ✔ |
|---|---|---|---|
| 4.4.1 | Mira la lista | Ve `VV-2026-01` y `VV-2026-02` de la cooperativa vinculada, con precio y disponibilidad | ☐ |
| 4.4.2 | Marca *Comparar* en ambos y pulsa *Comparar lotes (2/4)* | Se muestran lado a lado origen, proceso, calidad, precio y plazo | ☐ |
| 4.4.3 | Busca `Valle Verde` y luego `Gesha` | La búsqueda por proveedor y por variedad filtra la lista | ☐ |
| 4.4.4 | Abre `VV-2026-01` | La ficha muestra los mismos datos que publicó la cooperativa | ☐ |

---

## 5. Documentos del lote (HU-12, corrección G3)

| # | Ventana | Acción | Datos | Resultado esperado | ✔ |
|---|---|---|---|---|---|
| 5.1 | Cooperativa | En la ficha de `VV-2026-01`, sección de documentos: *Tipo de documento* `Ficha técnica`, elige un PDF, *Adjuntar documento* | PDF menor a 5 MB | Aparece en la lista con *Descargar* y *Eliminar* | ☐ |
| 5.2 | Cooperativa | Adjunta un segundo documento de tipo `Análisis de calidad` (imagen PNG o JPG) | — | Aparece en la lista | ☐ |
| 5.3 | Cooperativa | **Prueba de error:** un archivo `.exe` o `.zip` | — | Es rechazado (solo PDF, imagen, Word, Excel o CSV) | ☐ |
| 5.4 | Cooperativa | **Prueba de error:** un archivo de más de 5 MB | — | Es rechazado por tamaño | ☐ |
| 5.5 | Tostadora | Abre *Lotes* → `VV-2026-01` | — | Ve el lote y los documentos de la cooperativa; pulsa *Descargar* y el archivo se descarga bien | ☐ |
| 5.6 | Tostadora | Adjunta un documento propio (tipo `Respaldo de trazabilidad`) | PDF | Lo ve en su lista | ☐ |
| 5.7 | Cooperativa | Recarga la ficha del lote | — | **No ve** el documento de la tostadora (los documentos del tostador son privados) | ☐ |
| 5.8 | Tostadora | Intenta eliminar el documento de la cooperativa | — | No ofrece *Eliminar* sobre documentos ajenos (solo quien adjuntó puede eliminar) | ☐ |
| 5.9 | Cooperativa | Elimina el documento `Análisis de calidad` | — | Desaparece de la lista | ☐ |

---

## 6. Lote manual de la tostadora (HU-11)

Ventana **tostadora**. Menú *Lotes* → *Registrar lote manual* (aparece porque hay un proveedor sin vincular: Finca Don Pepe).

| # | Acción | Datos | Resultado esperado | ✔ |
|---|---|---|---|---|
| 6.1 | Elige el proveedor `Finca Don Pepe` y completa | Región `Junín`, Variedad `Catimor`, Proceso `Natural`, Año `2026`, Parcela o finca `Finca Don Pepe`, Altitud `1400`, Código `DONPEPE-2026-01`, Kg por saco `69`, Precio `24`, Disponibilidad `120`, Pedido mínimo `30`, Plazo `5` días, Moneda Soles | Se guarda y aparece en *Lotes* con la etiqueta "Registrado por el tostador" | ☐ |
| 6.2 | Entra con la cooperativa a *Mis lotes* | — | **No** ve este lote (es privado de la tostadora) | ☐ |

---

## 7. Compras (HU-13, HU-15; corrección J3: moneda, tipo de cambio e IGV)

Ventana **tostadora**. Abre el lote `VV-2026-01` desde *Lotes*; abajo está "Registrar compra acordada".

### 7.1 Compra en soles con IGV

| Campo | Valor |
|---|---|
| Cantidad acordada (kg) | `92` (dos sacos de 46 kg) |
| Precio acordado (S/ por kg) | `28.50` |
| Entrega acordada | la fecha que propone el sistema |
| Moneda de la operación | `Soles (PEN)` |
| Aplicar IGV a esta compra | marcado, IGV `18` |

| # | Acción | Resultado esperado | ✔ |
|---|---|---|---|
| 7.1.1 | **Prueba de error:** cantidad `10` (menor al pedido mínimo de 30) | El campo no la acepta | ☐ |
| 7.1.2 | Confirma la compra de 92 kg | Compra #1 creada | ☐ |
| 7.1.3 | Entra a *Compras* y mira la tarjeta | Estado "Pendiente de recepción". Acordado 92 kg, Precio por kg S/ 28,50, Importe **S/ 2,622.00**, IGV (18 %) **S/ 471.96**, Total con IGV **S/ 3,093.96**, Recibido 0 kg, Saldo pendiente 92 kg | ☐ |
| 7.1.4 | Regresa al lote `VV-2026-01` | La disponibilidad **sigue en 300 kg**: la compra no descuenta el lote; la actualiza la cooperativa | ☐ |

### 7.2 Compra en dólares con IGV

Abre `VV-2026-02` y registra:

| Campo | Valor |
|---|---|
| Cantidad / Precio | `46` kg / `9.00` |
| Moneda de la operación | `Dólares (USD)` |
| Tipo de cambio | *(déjalo vacío en el primer intento)* |
| Aplicar IGV | marcado, `18` |

| # | Acción | Resultado esperado | ✔ |
|---|---|---|---|
| 7.2.1 | Confirma sin tipo de cambio | Mensaje "Indica el tipo de cambio (soles por dólar) de la compra." y no se crea | ☐ |
| 7.2.2 | Escribe tipo de cambio `3.7500` y confirma | Compra #2 creada | ☐ |
| 7.2.3 | En *Compras* mira la tarjeta | Importe **US$ 414.00**, IGV **US$ 74.52**, Total con IGV **US$ 488.52**, Tipo de cambio "S/ 3.7500 por US$", Total en soles **S/ 1,831.95** | ☐ |

### 7.3 Compra sin IGV y filtros

| # | Acción | Resultado esperado | ✔ |
|---|---|---|---|
| 7.3.1 | En `VV-2026-01` registra una compra de `40` kg a `28.50` en soles, **sin** marcar IGV | Compra #3. En *Compras* figura "IGV: No aplicado" | ☐ |
| 7.3.2 | En *Compras* usa *Mostrar compras*: `Pendientes`, `Recibidas`, `Todas` | Hoy las tres compras están pendientes; *Recibidas* indica "No hay compras con este estado." | ☐ |
| 7.3.3 | Usa el filtro *Proveedor* y elige la cooperativa | Se listan las compras de ese proveedor | ☐ |
| 7.3.4 | En *Proveedores* pulsa *Historial de compras* de la cooperativa | Lleva a *Compras* filtrado por ese proveedor (HU-15) | ☐ |
| 7.3.5 | Cooperativa → *Vínculos y pedidos*, panel "Pedidos de mis tostadoras" | Ve las compras #1, #2 y #3 de la tostadora con cantidad, fecha y estado | ☐ |

---

## 8. Recepción de la compra (HU-14; correcciones G1 y G2)

Ventana **tostadora**, menú *Compras*. En cada compra pendiente hay "Registrar recepción de compra #N".

### 8.1 Compra #1: diferencia de peso, precio final y calidad

| # | Acción | Datos | Resultado esperado | ✔ |
|---|---|---|---|---|
| 8.1.1 | Abre "Registrar recepción de compra #1". **Prueba de error:** peso `90` sin observaciones | Peso recibido `90`, precio final `28.50` | "Indica el motivo de la diferencia de peso." | ☐ |
| 8.1.2 | Agrega la observación | Observaciones de entrega `2 kg de merma por humedad` | — | ☐ |
| 8.1.3 | **Prueba de error:** cambia el precio final sin motivo | Precio final `27.00` | "Indica el motivo de la variación de precio." | ☐ |
| 8.1.4 | Agrega el motivo | Motivo de la variación de precio `Puntaje menor al acordado` | — | ☐ |
| 8.1.5 | Abre *Evaluación de calidad al recibir (opcional)* y completa | Puntaje de cata `84.5`, Humedad `11.2`, Actividad de agua `0.56`, Notas de sabor `Panela, cacao`, Notas de aroma `Dulce, caramelo`, Resultados de control o laboratorio `Humedad conforme` | Los campos aceptan los valores (puntaje 0 a 100, humedad 0 a 100, a_w 0 a 1) | ☐ |
| 8.1.6 | Pulsa *Confirmar recepción* | — | La compra pasa a **Recibida**. Se ve "Recepción 1 · fecha · 90 kg · Precio final S/ 27,00 (Puntaje menor al acordado) · Cata 84.5 · 2 kg de merma por humedad". Diferencia de peso: −2 kg | ☐ |
| 8.1.7 | Verifica que la orden conserva el precio acordado | — | "Precio por kg" sigue en S/ 28,50 (el precio final queda en la recepción) | ☐ |
| 8.1.8 | Intenta recibir de nuevo la compra #1 | — | Ya no ofrece registrar recepción | ☐ |

### 8.2 Compra #2: recepción exacta

| # | Acción | Resultado esperado | ✔ |
|---|---|---|---|
| 8.2.1 | En la compra #2 pon peso recibido `46` y deja el precio final igual, sin evaluación de calidad; confirma | Pasa a **Recibida** sin pedir motivos | ☐ |
| 8.2.2 | Filtro *Recibidas* | Aparecen #1 y #2; la #3 sigue en *Pendientes* | ☐ |
| 8.2.3 | En *Proveedores* mira el cumplimiento de la cooperativa (tarjeta del proveedor) | Ya no dice "Sin entregas completadas…": muestra los kilos recibidos, las entregas a tiempo y el número de compras recibidas | ☐ |
| 8.2.4 | Cooperativa → "Pedidos de mis tostadoras" | Las compras #1 y #2 figuran como recibidas, con la cantidad recibida | ☐ |

---

## 9. Inventario y movimientos (HU-16, HU-17)

Ventana **tostadora**, menú *Inventario*.

| # | Acción | Datos | Resultado esperado | ✔ |
|---|---|---|---|---|
| 9.1 | Mira *Existencias por lote* | — | `VV-2026-01`: **90 kg**; `VV-2026-02`: **46 kg** (las recepciones generaron las entradas) | ☐ |
| 9.2 | *Registrar movimiento*: Lote `VV-2026-01`, Tipo `Consumo`, Cantidad `20`, Motivo `Tueste del lunes` → *Guardar movimiento* | — | Existencias de `VV-2026-01`: **70 kg** | ☐ |
| 9.3 | Vuelve a elegir el lote `VV-2026-01` (el selector regresa al primer lote después de guardar). Tipo `Merma`, Cantidad `5`, Motivo `Piedras y defectos` | — | **65 kg** | ☐ |
| 9.4 | Tipo `Ajuste`, "Variación con signo" `-3`, sin motivo | — | No guarda: el motivo es obligatorio en los ajustes | ☐ |
| 9.5 | Mismo ajuste con Motivo `Conteo físico` | — | **62 kg** | ☐ |
| 9.6 | **Prueba de error:** Consumo de `1000` kg | — | "La cantidad supera las existencias del lote"; no se registra | ☐ |
| 9.7 | *Historial de movimientos* | — | Muestra, del más reciente al más antiguo, el ajuste, la merma, el consumo y las dos entradas por recepción | ☐ |
| 9.8 | Filtro *Filtrar por lote* = `VV-2026-02` | — | Solo la entrada de 46 kg | ☐ |
| 9.9 | En el historial, una entrada por recepción | — | Tiene un enlace a la compra de origen (trazabilidad) | ☐ |

---

## 10. Historial de consumo, pronóstico y reposición (HU-18 a HU-22; correcciones J1, J2, G4)

Ventana **tostadora**.

### 10.1 Importar el historial

En *Inventario* abre *Importar historial de consumo*. El archivo debe tener las columnas `fecha` y `kg_consumidos` (fechas `AAAA-MM-DD`).

| # | Archivo | Resultado esperado | ✔ |
|---|---|---|---|
| 10.1.1 | `consumo-sin-columnas.csv` | Error: faltan las columnas fecha y kg_consumidos; no guarda nada | ☐ |
| 10.1.2 | `consumo-con-errores.csv` | Error con el detalle por fila (fecha no válida, kg_consumidos negativo, no es un número, vacío); **no se guarda nada** | ☐ |
| 10.1.3 | Un archivo `.txt` o `.pdf` | Rechazado: solo `.csv` o `.xlsx` | ☐ |
| 10.1.4 | `consumo-3-semanas.csv` | Se importa, pero en *Pronóstico* sigue sin poder pronosticar: faltan semanas (se necesitan al menos 4) | ☐ |
| 10.1.5 | `consumo-8-semanas.csv` | Se importa. *Pronóstico* ya calcula con **promedio móvil** y el panel *Método y evaluación* explica que el historial es insuficiente para la TCN (necesita al menos 34 semanas) | ☐ |
| 10.1.6 | `consumo-40-semanas.csv` | Se importa. *Pronóstico* usa la **TCN** si el modelo está en el servidor; si no, indica el motivo del respaldo | ☐ |
| 10.1.7 | Importa otra vez `consumo-40-semanas.csv` | No duplica semanas (reimportar corrige, no suma) | ☐ |

### 10.2 Pronóstico

| # | Acción | Resultado esperado | ✔ |
|---|---|---|---|
| 10.2.1 | Abre *Pronóstico* | "Necesidad neta de reposición" en kg, "Consumo semanal" cercano a 14 kg y "Cobertura en almacén" en días | ☐ |
| 10.2.2 | Cambia entre *Gráfico* y *Tabla* en "Vista del consumo" | Se ven 4 semanas de demanda prevista en ambos formatos | ☐ |
| 10.2.3 | Abre *Método y evaluación* | Muestra el método usado, el error de referencia (MAPE) sobre las últimas semanas y el motivo del método | ☐ |
| 10.2.4 | En *Balance de abastecimiento* revisa | El saldo descuenta las existencias y las compras con entrega prevista en 28 días (la compra #3 pendiente cuenta como "Por recibir") | ☐ |

### 10.3 Recomendación de compra, sacos y presupuesto

> La propuesta por sacos y el presupuesto aparecen solo cuando el lote necesita reposición (el plazo de reposición supera la cobertura). Si no los ves en un lote, elige otro lote o importa antes un historial de consumo más largo (sección 10.1).

| # | Acción | Resultado esperado | ✔ |
|---|---|---|---|
| 10.3.1 | En *Simular el plazo de reposición* elige el lote `VV-2026-01 · Caturra · 10 días` | Muestra Disponible, Pedido mínimo y "Si compras hoy, llega el …", y si el plazo cabe dentro de la cobertura actual | ☐ |
| 10.3.2 | Mira "Propuesta de compra por sacos" | "El proveedor vende en sacos de 46 kg" y cuántos sacos conviene pedir, redondeado hacia arriba al saco completo | ☐ |
| 10.3.3 | Mira "Presupuesto estimado de la reposición" | Importe estimado en soles, con el desglose por tipo de grano (kilos, precio promedio por kg, importe), calculado con las compras de los últimos 90 días. Las compras en dólares se convierten con su tipo de cambio | ☐ |
| 10.3.4 | Cambia al lote `VV-2026-02` | Los sacos pasan a ser de 69 kg | ☐ |

### 10.4 Del pedido tostado al café verde (J2)

En el panel "Del pedido tostado al café verde":

| # | Acción | Datos | Resultado esperado | ✔ |
|---|---|---|---|---|
| 10.4.1 | Pedido tostado (kg) `100`, Rendimiento del tostado (%) `80` → *Calcular café verde* | — | **125 kg** de café verde | ☐ |
| 10.4.2 | Cambia el rendimiento a `85` | — | **117.65 kg** (se redondea hacia arriba a 2 decimales) | ☐ |
| 10.4.3 | **Prueba de error:** rendimiento `40` y luego `120` | — | Rechazado (el rango válido es 50 % a 100 %) | ☐ |
| 10.4.4 | Pulsa *Guardar rendimiento como predeterminado* con `82` | — | Confirma el guardado; al recargar el panel el rendimiento propuesto es 82 | ☐ |
| 10.4.5 | Abre *Cálculos guardados* | — | Lista los cálculos hechos con kg tostado, rendimiento y kg verde | ☐ |

---

## 11. Resumen y alertas (HU-21, HU-22)

| # | Acción | Resultado esperado | ✔ |
|---|---|---|---|
| 11.1 | Tostadora → *Resumen* | "Resumen de abastecimiento" con "Plan de reposición" y *Revisar recomendación →* (lleva a *Pronóstico*) | ☐ |
| 11.2 | Mira "Balance a cuatro semanas" | Consumo previsto, En inventario (**62 + 46 = 108 kg**), Por recibir en el periodo (**40 kg** de la compra #3) y Pendiente de cubrir | ☐ |
| 11.3 | Provoca la alerta: en *Inventario* registra un **Consumo** de `60` kg del lote `VV-2026-01` y `40` kg de `VV-2026-02` (deja las existencias casi en cero) | — | En *Resumen*, panel "Requiere atención", aparece **Alerta de stock bajo** (las existencias duran menos que el plazo de entrega), y debajo "Compra #3 · 40 kg por recibir" | ☐ |
| 11.4 | Pulsa *Ver detalle →* | — | Lleva a la pantalla pertinente (compras o lotes) | ☐ |
| 11.5 | Recibe la compra #3 con `40` kg y vuelve al *Resumen* | — | La alerta de stock bajo desaparece (puede quedar "Próxima reposición" si la fecha límite de compra es cercana) y el balance se actualiza. La compra #3 ya no figura por recibir | ☐ |

---

## 12. Permisos entre roles (HU-04)

| # | Quién | Acción | Resultado esperado | ✔ |
|---|---|---|---|---|
| 12.1 | Cooperativa | Escribe en la barra de direcciones `<URL>/inventario` | Pantalla "Acceso restringido" con el botón *Volver a mi panel* | ☐ |
| 12.2 | Cooperativa | Repite con `<URL>/pronostico` y `<URL>/compras` | Igual | ☐ |
| 12.3 | Tostadora | Escribe `<URL>/publicar` | "Acceso restringido" | ☐ |
| 12.4 | Sin sesión | Cierra sesión y abre `<URL>/inventario` | Te lleva a la pantalla de entrada | ☐ |
| 12.5 | Tostadora B (opcional, la de rechazo) | Entra a *Lotes* y a *Compras* | No ve ningún lote ni compra de la tostadora principal | ☐ |

---

## 13. Idioma, tema y accesibilidad

| # | Acción | Resultado esperado | ✔ |
|---|---|---|---|
| 13.1 | Pulsa el botón de idioma de la barra superior | La interfaz cambia a inglés y vuelve a español | ☐ |
| 13.2 | Pulsa el botón de tema | Cambia entre claro y oscuro y lo recuerda al recargar | ☐ |
| 13.3 | Con el teclado, pulsa Tab al entrar a una pantalla | El primer enlace tras recargar la pantalla es "Ir al contenido" y los campos muestran el foco | ☐ |
| 13.4 | Reduce la ventana al ancho de un teléfono | Se sigue pudiendo usar el menú y los formularios | ☐ |

---

## 14. Lista de cierre

Marca la lista solo cuando todas las secciones anteriores estén completas.

| Área | Historias / correcciones | Sección | Estado |
|---|---|---|---|
| Registro, acceso y roles | HU-01, HU-02, HU-04 | 1 y 12 | ☐ |
| Proveedores e invitación | HU-03, HU-05, HU-06, HU-07 | 2 y 3 | ☐ |
| Aprobación del comprador | A1 | 3 | ☐ |
| Lotes y disponibilidad | HU-08, HU-09, HU-10, HU-11 | 4 y 6 | ☐ |
| Ficha técnica del lote | Á1, Á2, Á3, Á4, Á5 | 4 | ☐ |
| Documentos del lote | HU-12, G3 | 5 | ☐ |
| Compras | HU-13, HU-15, J3 | 7 | ☐ |
| Recepción | HU-14, G1, G2 | 8 | ☐ |
| Inventario | HU-16, HU-17 | 9 | ☐ |
| Consumo y pronóstico | HU-18, HU-19, HU-20 | 10 | ☐ |
| Recomendación, sacos y presupuesto | HU-21, HU-22, J1, G4 | 10 y 11 | ☐ |
| Rendimiento del tostado | J2 | 10 | ☐ |

---

## 15. Cómo reportar una falla

Copia esta plantilla por cada problema:

```
Sección y paso:        (ej. 8.1.3)
Cuenta y rol:          (tostadora / cooperativa, correo)
Qué hice (datos):
Qué esperaba:
Qué pasó:
Captura de pantalla:   (sí / no)
Fecha y hora:
```

## Notas para quien evalúa

- Los importes de la guía se calculan con las fórmulas del sistema: importe = cantidad × precio; IGV = importe × porcentaje; total con IGV = importe + IGV; total en soles = total con IGV × tipo de cambio.
- Los textos entre comillas son los que muestra la pantalla; si cambia la redacción pero el comportamiento es el esperado, el paso se considera correcto.
- La TCN solo se usa con 34 o más semanas de historial y si el modelo está desplegado; con menos semanas el sistema usa el promedio móvil de 4 semanas y lo explica en *Método y evaluación*.
- Las compras no descuentan la disponibilidad del lote: la actualiza la cooperativa.
