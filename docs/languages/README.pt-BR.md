# GridRoll

[English](../../README.md) · [简体中文](../../README.zh-CN.md) · [日本語](../../README.ja.md) · [Deutsch](../../README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · **Português (Brasil)** · [한국어](README.ko.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Polski](README.pl.md)

Firmware ZMK para o PandaKB GridRoll de 47 teclas, com encoder à esquerda, trackball PAW3222 à direita e USB ou Bluetooth. **A metade direita se conecta ao computador como GridRoll. A esquerda se conecta sem fio à direita.** O repositório contém o firmware e a documentação.

[Mapa de teclas padrão e guia rápido](#default-keymap)

## Download e atualização

Abra uma execução bem-sucedida no [GitHub Actions](https://github.com/PandaKBLab/GridRoll-zmk-config/actions/workflows/build.yml) e baixe o único ZIP **GridRoll-firmware**. Ele contém três arquivos UF2.

- `GridRoll-left.uf2`
- `GridRoll-right.uf2`
- `GridRoll-settings-reset.uf2`

Grave o arquivo esquerdo ou direito na metade correspondente. **Use settings-reset somente para apagar configurações e pareamentos.** A atualização normal preserva esses dados. Para um módulo E73/nRF52840 novo, siga a [instalação inicial](../first-flash.md). Os arquivos ficam disponíveis por 30 dias.

<a name="default-keymap"></a>

## Mapa de teclas padrão

<a name="quick-start"></a>

### Guia rápido

| O que fazer | Como usar as teclas |
| --- | --- |
| Usar as quatro setas | Segure **Fn** ao lado do Enter direito e toque em **M / , / . / /** na metade direita para **← / ↓ / ↑ / →**. |
| Digitar números e símbolos | Segure **Symbols** ao lado do Espaço esquerdo. Os números **1–0** ficam na fileira principal. Os símbolos ficam na superior e na terceira. |
| Trocar de dispositivo Bluetooth | Segure **Fn** à direita e toque em **A / S / D / F / G** à esquerda para selecionar o perfil **0–4**. |
| Clicar pelo teclado | Mova a bola e toque em **J** ou **K** à direita para clicar com o botão esquerdo ou direito. Para ativar Mouse manualmente, segure Fn, toque em **B** à esquerda e solte Fn. Toque em **Esc** à esquerda para sair. |
| Mover o ponteiro com precisão | Em Mouse, segure a posição do Espaço esquerdo e mova a bola a um quarto da velocidade normal. Solte para voltar à velocidade normal. |
| Rolar com a bola | Mova a bola enquanto segura **Fn** à direita na Base ou **M** à direita na camada Mouse. |

A Base usa QWERTY e há oito camadas. L0–L3 vêm configuradas. L4–L7 são editáveis, com teclas e encoder sem ação inicial.

[0 · Base (QWERTY)](#layer-0) · [1 · Mouse](#layer-1) · [2 · Símbolos](#layer-2) · [3 · Funções](#layer-3) · [4 · Camada personalizada 4](#layer-4) · [5 · Camada personalizada 5](#layer-5) · [6 · Camada personalizada 6](#layer-6) · [7 · Camada personalizada 7](#layer-7) · [Combos](#combos) · [Macros](#macros) · [Outras funções das teclas](#other-key-behaviors)

Um rótulo comum indica a ação ao pressionar. `Hold L2/L3` ativa a camada enquanto você segura a tecla, `Go L0/L1` troca de camada ao pressionar, `TRNS` usa a atribuição da próxima camada inferior ativa e `—` indica ausência de ação. Os números pequenos marcam posições físicas. O círculo indica a abertura do trackball.

[Atribuições exatas](../keymap.md)

O mapa salvo tem prioridade. Para voltar ao mapa de fábrica, anote suas atribuições, escolha **Restore Stock Settings** para o mapa no ZMK Studio e salve. Os pareamentos são preservados. O DYA guarda as configurações do encoder separadamente. Os valores de fábrica são rolagem em L0–L2, volume em L3 e nenhuma ação em L4–L7.

<a name="layer-0"></a>

### 0 · Base (QWERTY)

Ativa ao ligar. Espaço esquerdo e Enter direito são teclas comuns. As setas para esquerda, baixo e direita ficam na fileira inferior direita.

![L0 · Base (QWERTY)](../keymap/layer-0.svg)

<a name="layer-1"></a>

### 1 · Mouse

Mova a bola fora do intervalo de proteção de digitação ou segure Fn e toque em B. Use Esc para voltar à Base.

![L1 · Mouse](../keymap/layer-1.svg)

<a name="layer-2"></a>

### 2 · Símbolos

Segure Symbols, à esquerda do Espaço esquerdo. A fileira principal digita os números.

![L2 · Símbolos](../keymap/layer-2.svg)

<a name="layer-3"></a>

### 3 · Funções

Segure Fn à direita do Enter. Na camada Mouse, segure M para rolar com a bola. A fileira superior envia F1–F12.

![L3 · Funções](../keymap/layer-3.svg)

<a name="layer-4"></a>

### 4 · Camada personalizada 4

No ZMK Studio, configure as teclas da camada e atribua **Momentary Layer** com o número escolhido a uma tecla acessível da Base. Salve e segure a tecla atribuída para usar a camada. No código-fonte, use `&mo 4` até `&mo 7`.

![L4 · Camada personalizada 4](../keymap/layer-4.svg)

<a name="layer-5"></a>

### 5 · Camada personalizada 5

Configure as teclas e o acesso à camada como em [L4](#layer-4).

![L5 · Camada personalizada 5](../keymap/layer-5.svg)

<a name="layer-6"></a>

### 6 · Camada personalizada 6

Configure as teclas e o acesso à camada como em [L4](#layer-4).

![L6 · Camada personalizada 6](../keymap/layer-6.svg)

<a name="layer-7"></a>

### 7 · Camada personalizada 7

Configure as teclas e o acesso à camada como em [L4](#layer-4).

![L7 · Camada personalizada 7](../keymap/layer-7.svg)

<a name="combos"></a>

## Combos

Não há combos predefinidos. No DYA Studio, abra **Keymap → Combos**, selecione as teclas que serão pressionadas juntas, escolha a ação e salve. É possível configurar até **8 combos**.

Nos atalhos Fn, segure a tecla de camada e toque na tecla desejada. A bola também pode ativar Mouse automaticamente.

<a name="macros"></a>

## Macros

O mapa padrão não atribui macros nem ações por toques múltiplos às teclas. Em **Keymap** no DYA Studio, use **Macros** para criar até **8 sequências** e **Tapdances** para configurar até **16 comportamentos** que variam conforme o número de toques. Atribua cada macro ou Tap Dance a uma tecla e clique em **Save**. O ZMK Studio continua disponível para remapear as teclas.

<a name="other-key-behaviors"></a>

## Outras funções das teclas

O encoder esquerdo rola para cima ou para baixo (sentido horário ou anti-horário) em L0–L2 e ajusta o volume em L3. Pressioná-lo na Base envia clique do meio.

Mantenha o **Tap Time** em **5 ms** para `wheel_up` e `wheel_down`. Cada passo do encoder envia um evento de rolagem imediato. O aviso de 16 ms do DYA se aplica à rolagem ou ao movimento periódico do ponteiro (`&msc` ou `&mmv`). Se usar essas ações, escolha um tempo maior que o período de acionamento, por exemplo **20 ms** para um período de **16 ms**.

A resolução nativa é de **798 CPI**. A proteção de digitação dura 200 ms. Mouse sai após 1200 ms de inatividade do mouse e permanece ativa durante um arraste. Com escala DYA de 1/1, o modo de precisão equivale a cerca de 200 DPI. O DYA ajusta ponteiro, rolagem e encoder.

## USB, Bluetooth e Studio

Os dois editores permitem editar sem tecla de desbloqueio. Para usar [ZMK Studio](https://zmk.studio/) ou [DYA Studio](https://studio.dya.cormoran.works/) com cabo, conecte o USB direito, selecione a saída com **Fn+X** e escolha a porta serial. Uma nova conexão USB reconhecida tem prioridade. Para DYA sem fio, emparelhe o computador, escolha o perfil do computador, selecione a saída BLE com **Fn+C**, abra a descoberta de até 60 s com **Fn+V** e procure novamente. **Fn+Z** apaga o pareamento do perfil ativo.

## Energia e LEDs

Na bateria, o teclado fica ocioso após 30 s e entra em suspensão profunda após 30 min de inatividade. Se as duas metades estiverem em suspensão, pressione uma tecla em cada uma, em qualquer ordem, para reativá-las. A metade direita precisa se reconectar à esquerda e ao computador para transmitir os comandos da metade esquerda. O primeiro toque pode servir apenas para reativar a metade correspondente. O LED vermelho indica a conexão à direita ou bateria fraca na metade correspondente. O azul indica o ciclo de carga.

[Studio sem fio](../studio-wireless.md) · [LEDs](../led-status.md) · [Compatibilidade](../hardware.md) · [Validação](../validation.md) · [Avisos de licenças](../../THIRD_PARTY_NOTICES.md)

O código original usa a licença [MIT](../../LICENSE). O registro de validação lista as compilações e os testes físicos pendentes.
