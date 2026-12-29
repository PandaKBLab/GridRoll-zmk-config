# GridRoll

[English](../../README.md) · [简体中文](../../README.zh-CN.md) · [日本語](../../README.ja.md) · [Deutsch](../../README.de.md) · [Français](README.fr.md) · **Español** · [Português (Brasil)](README.pt-BR.md) · [한국어](README.ko.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Polski](README.pl.md)

Firmware ZMK para PandaKB GridRoll. Tiene 47 teclas, un codificador a la izquierda, un trackball PAW3222 a la derecha y conexión USB o Bluetooth. **La mitad derecha se conecta al ordenador como GridRoll y la izquierda se enlaza con la derecha por vía inalámbrica.** El repositorio incluye el firmware y su documentación.

[Distribución predeterminada e inicio rápido](#default-keymap)

## Descarga y actualización

Abre una ejecución correcta en [GitHub Actions](https://github.com/PandaKBLab/GridRoll-zmk-config/actions/workflows/build.yml) y descarga el único archivo **GridRoll-firmware**. Contiene tres archivos UF2.

- `GridRoll-left.uf2`
- `GridRoll-right.uf2`
- `GridRoll-settings-reset.uf2`

Instala el archivo izquierdo o derecho en la mitad correspondiente. **Usa settings-reset solo para borrar los ajustes y los emparejamientos.** Una actualización normal los conserva. Para un módulo E73/nRF52840 nuevo, sigue la [instalación inicial](../first-flash.md). Los archivos se conservan 30 días.

<a name="default-keymap"></a>

## Distribución predeterminada

<a name="quick-start"></a>

### Inicio rápido

| Qué quieres hacer | Qué teclas pulsar |
| --- | --- |
| Usar las cuatro flechas | Mantén **Fn** a la derecha, junto a Intro, y pulsa **M / , / . / /** en la mitad derecha para **← / ↓ / ↑ / →**. |
| Escribir números y símbolos | Mantén **Symbols**, junto a la barra espaciadora izquierda. Los números **1–0** están en la fila central y los símbolos en la superior y la tercera. |
| Cambiar de dispositivo Bluetooth | Mantén **Fn** a la derecha y pulsa **A / S / D / F / G** a la izquierda para elegir el perfil **0–4**. |
| Hacer clic con el teclado | Mueve la bola y pulsa **J** o **K** a la derecha para hacer clic izquierdo o derecho. Para activar Mouse manualmente, mantén Fn, pulsa **B** a la izquierda y suelta Fn. Pulsa **Esc** a la izquierda para salir. |
| Mover el puntero con precisión | En Mouse, mantén pulsada la posición de la barra espaciadora izquierda y mueve la bola al 25 % de la velocidad habitual. Suelta para recuperarla. |
| Desplazarse con el trackball | Mueve la bola mientras mantienes **Fn** a la derecha en Base o **M** a la derecha en Mouse. |

La distribución Base es QWERTY y hay ocho capas. L0–L3 vienen configuradas y L4–L7 son editables. En las capas vacías, las teclas y el codificador no tienen acciones asignadas de fábrica.

[0 · Base (QWERTY)](#layer-0) · [1 · Ratón](#layer-1) · [2 · Símbolos](#layer-2) · [3 · Funciones](#layer-3) · [4 · Capa personalizada 4](#layer-4) · [5 · Capa personalizada 5](#layer-5) · [6 · Capa personalizada 6](#layer-6) · [7 · Capa personalizada 7](#layer-7) · [Combinaciones](#combos) · [Macros](#macros) · [Otras funciones de las teclas](#other-key-behaviors)

Una etiqueta normal indica la acción al pulsar. `Hold L2/L3` activa la capa mientras mantienes la tecla, `Go L0/L1` cambia de capa al pulsar, `TRNS` toma la asignación de la siguiente capa inferior activa y `—` indica que no hay acción. Los números pequeños indican posiciones físicas y el círculo señala el hueco del trackball.

[Asignaciones exactas](../keymap.md)

La distribución guardada tiene prioridad. Para recuperar la de fábrica, anota tus asignaciones y usa **Restore Stock Settings** para el mapa de teclas en ZMK Studio. Guarda los cambios. Se conservan los emparejamientos. DYA gestiona aparte los ajustes del codificador. Los valores de fábrica son desplazamiento en L0–L2, volumen en L3 y ninguna acción en L4–L7.

<a name="layer-0"></a>

### 0 · Base (QWERTY)

Activa al encender. Espacio izquierdo e Intro derecho son teclas normales. Abajo a la derecha están las flechas izquierda, abajo y derecha.

![L0 · Base (QWERTY)](../keymap/layer-0.svg)

<a name="layer-1"></a>

### 1 · Ratón

Mueve la bola fuera del intervalo de protección de escritura o mantén Fn y pulsa B. Pulsa Esc para volver a Base.

![L1 · Ratón](../keymap/layer-1.svg)

<a name="layer-2"></a>

### 2 · Símbolos

Mantén Symbols, a la izquierda de la barra espaciadora izquierda. La fila central introduce números.

![L2 · Símbolos](../keymap/layer-2.svg)

<a name="layer-3"></a>

### 3 · Funciones

Mantén Fn, a la derecha de Intro. En Mouse, mantén M para usar el desplazamiento con la bola. La fila superior envía F1–F12.

![L3 · Funciones](../keymap/layer-3.svg)

<a name="layer-4"></a>

### 4 · Capa personalizada 4

En ZMK Studio, asigna las teclas de la capa y asigna **Momentary Layer** con su número a una tecla accesible de Base. Guarda y mantén pulsada esa tecla para usar la capa. En el código, usa desde `&mo 4` hasta `&mo 7`.

![L4 · Capa personalizada 4](../keymap/layer-4.svg)

<a name="layer-5"></a>

### 5 · Capa personalizada 5

Asigna las teclas y el acceso a la capa como en [L4](#layer-4).

![L5 · Capa personalizada 5](../keymap/layer-5.svg)

<a name="layer-6"></a>

### 6 · Capa personalizada 6

Asigna las teclas y el acceso a la capa como en [L4](#layer-4).

![L6 · Capa personalizada 6](../keymap/layer-6.svg)

<a name="layer-7"></a>

### 7 · Capa personalizada 7

Asigna las teclas y el acceso a la capa como en [L4](#layer-4).

![L7 · Capa personalizada 7](../keymap/layer-7.svg)

<a name="combos"></a>

## Combinaciones

No hay combinaciones predefinidas. En DYA Studio, abre **Keymap → Combos**, elige las teclas que pulsarás a la vez y la acción que activarán, y guarda los cambios. Puedes configurar hasta **8 combinaciones**.

Para los atajos con Fn, mantén la tecla de capa y pulsa la tecla objetivo. La bola también puede activar Mouse automáticamente.

<a name="macros"></a>

## Macros

El mapa de fábrica no asigna macros ni acciones por pulsaciones múltiples. En **Keymap** de DYA Studio, usa **Macros** para crear hasta **8 secuencias** y **Tapdances** para configurar hasta **16 comportamientos** que varían según el número de pulsaciones. Asigna cada macro o Tap Dance a una tecla y pulsa **Save**. También puedes seguir usando ZMK Studio para reasignar teclas.

<a name="other-key-behaviors"></a>

## Otras funciones de las teclas

El codificador izquierdo desplaza hacia arriba o hacia abajo (giro horario o antihorario) en L0–L2 y ajusta el volumen en L3. Al pulsarlo en Base hace clic central.

Mantén **Tap Time** en **5 ms** para `wheel_up` y `wheel_down`. Cada paso del codificador envía de inmediato un evento de desplazamiento. El aviso de 16 ms de DYA se aplica al desplazamiento o movimiento periódico del puntero (`&msc` o `&mmv`). Si eliges estas acciones, usa un tiempo mayor que el periodo de activación, por ejemplo **20 ms** para un periodo de **16 ms**.

El trackball usa **798 CPI nativos**. Hay 200 ms de protección al escribir. Mouse se desactiva tras 1200 ms sin actividad del ratón y permanece activo durante el arrastre. El modo de precisión equivale a unos 200 DPI con escala 1/1 en DYA. DYA permite ajustar el puntero, el desplazamiento y el codificador.

## USB, Bluetooth y Studio

Ambos editores permiten editar sin un gesto de desbloqueo. Para usar [ZMK Studio](https://zmk.studio/) o [DYA Studio](https://studio.dya.cormoran.works/) por cable, conecta el USB derecho, pulsa **Fn+X** para elegir la salida y selecciona su puerto serie. Una nueva conexión USB reconocida tiene prioridad. Para DYA inalámbrico, empareja el ordenador, elige su perfil, selecciona BLE con **Fn+C**, abre la detección con **Fn+V** durante un máximo de 60 s y vuelve a buscar. **Fn+Z** borra el emparejamiento del perfil activo.

## Alimentación e indicadores

Con batería, el teclado entra en reposo a los 30 s y en suspensión profunda a los 30 min de inactividad. Si ambas mitades están en suspensión, pulsa una tecla de cada mitad en el orden que prefieras para reactivarlas. La mitad derecha debe volver a conectarse a la izquierda y al ordenador para transmitir las pulsaciones de la izquierda. Es posible que la primera pulsación solo sirva para reactivar la mitad correspondiente. El LED rojo señala la conexión en la derecha o batería baja en la mitad correspondiente. El azul señala el ciclo de carga.

[Studio inalámbrico](../studio-wireless.md) · [Indicadores](../led-status.md) · [Compatibilidad](../hardware.md) · [Validación](../validation.md) · [Avisos de licencia](../../THIRD_PARTY_NOTICES.md)

El código original se distribuye bajo [MIT](../../LICENSE). El registro de validación recoge la compilación y las pruebas físicas pendientes.
