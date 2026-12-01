# Simulador de Comunicação Digital

Um simulador de comunicação digital desenvolvido em Python como trabalho prático para a disciplina de Redes de Computadores.

O projeto implementa um sistema completo de transmissão digital, desde a conversão de uma mensagem de texto em dados binários até a recuperação da mensagem original após sua transmissão por um canal com ruído.

São comparadas três técnicas de modulação digital sob a influência de Ruído Gaussiano Branco Aditivo (AWGN), avaliando a Taxa de Erro de Bits (BER) e a eficiência espectral.

## Objetivos do Projeto

O principal objetivo é investigar o comportamento de diferentes técnicas de modulação digital na presença de ruído gaussiano e compreender os compromissos entre a confiabilidade da transmissão e a eficiência no uso da largura de banda.

As seguintes técnicas são comparadas:

- **BASK (Binary Amplitude Shift Keying):** a informação é representada por variações na amplitude do sinal.
- **BFSK (Binary Frequency Shift Keying):** a informação é representada por variações na frequência do sinal.
- **BPSK (Binary Phase Shift Keying):** a informação é representada por variações na fase da portadora.

As três técnicas utilizam a mesma codificação de linha Manchester e são avaliadas sob as mesmas condições de simulação.

## Etapas da Transmissão

O simulador implementa as seguintes etapas:

1. **Codificação da fonte:** converte uma mensagem de texto ASCII em bits.
2. **Codificação de linha:** aplica a codificação Manchester para representar cada bit de informação utilizando dois chips.
3. **Modulação:** gera a forma de onda correspondente à técnica BASK, BFSK ou BPSK.
4. **Canal:** adiciona Ruído Gaussiano Branco Aditivo (AWGN) para simular interferências durante a transmissão.
5. **Demodulação:** processa a forma de onda recebida para estimar os chips transmitidos.
6. **Decodificação:** aplica a decodificação Manchester para recuperar a mensagem binária original.
7. **Avaliação:** calcula a quantidade de erros de bits e a BER, permitindo comparar as técnicas de modulação.

## Experimentos Implementados

O programa oferece dois experimentos independentes.

### Teste 1 — Transmissão de Mensagem

Permite que o usuário informe uma mensagem ASCII e selecione o SNR do canal.

A mensagem é transmitida utilizando as três técnicas de modulação. O receptor tenta reconstruir a mensagem original.

O experimento apresenta:
- Mensagem binária original.
- Sinal codificado em Manchester.
- Mensagem recebida por cada técnica de modulação.
- Quantidade e posições dos bits recuperados incorretamente.
- BER de cada técnica.
- Comparação entre as formas de onda transmitidas sem ruído e recebidas com ruído.

### Teste 2 — Comparação de Desempenho das Modulações

Avalia as três técnicas de modulação utilizando bits de informação gerados aleatoriamente, para diferentes valores de SNR.

O experimento gera:
- Medições experimentais de BER.
- Curvas teóricas de BER para comparação.
- Comparação da BER entre BASK, BFSK e BPSK.
- Comparação da eficiência espectral.

A simulação utiliza 100.000 bits de informação por técnica de modulação e avalia valores de SNR entre -20 dB e -6 dB.

## Tecnologias Utilizadas

- Python
- NumPy
- Matplotlib

## Estrutura do Projeto

```text
digital-communication-simulator/
│
├── main.py
├── config.py
├── source.py
├── encoder.py
├── modulation.py
├── channel.py
├── demodulation.py
├── metrics.py
├── visualization.py
│
├── results/
│   ├── test_1_message/
│   └── test_2_simulation/
│
├── README.md
└── .gitignore
```

Cada módulo é responsável por uma etapa específica do sistema de comunicação, mantendo a implementação organizada e facilitando sua compreensão.

## Requisitos

- Python 3
- NumPy
- Matplotlib

## Como Executar

Clone o repositório:

```bash
git clone (https://github.com/einvernici/digital-communication-simulator)
cd digital-communication-simulator
```

Instale as dependências:

```bash
python -m pip install numpy matplotlib
```

Execute o simulador:

```bash
python main.py
```

O menu principal oferece duas opções:

1. Transmissão de mensagem.
2. Comparação de desempenho das modulações.

Os gráficos gerados são salvos automaticamente nas respectivas pastas dentro de `results/`.

## Resultados e Análise

O simulador realiza dois testes complementares para avaliar o processo de transmissão digital e comparar o desempenho das técnicas de modulação BASK, BFSK e BPSK.

### Teste 1 — Transmissão de uma mensagem

O primeiro teste demonstra o funcionamento completo do sistema de comunicação. Uma mensagem em texto é convertida em bits utilizando a codificação ASCII, passa pela codificação de linha Manchester e é modulada utilizando cada uma das três técnicas implementadas.

Em seguida, o sinal é transmitido por um canal com ruído Gaussiano branco aditivo (AWGN). No receptor, os sinais são demodulados e decodificados para recuperar a mensagem original.

O teste permite observar:

- A conversão da mensagem original em uma sequência de bits.
- A aplicação da codificação Manchester.
- As diferenças entre as formas de onda geradas por BASK, BFSK e BPSK.
- O efeito do ruído sobre os sinais transmitidos.
- A recuperação da mensagem e a identificação de possíveis erros de bits.

**Codificação Manchester**

O gráfico abaixo apresenta a sequência original de bits e sua representação utilizando Manchester.

![Codificação Manchester](results/test_1_message/encoding.png)

**Sinais transmitidos e recebidos**

Os gráficos seguintes mostram os sinais transmitidos e recebidos para cada técnica de modulação. Os sinais recebidos incluem o ruído Gaussiano adicionado pelo canal, permitindo observar como o ruído altera as formas de onda.

![Sinais transmitidos e recebidos](results/test_1_message/sampled_signals.png)

Esse teste tem como objetivo demonstrar o funcionamento de ponta a ponta do sistema, e não estabelecer uma comparação estatística definitiva entre as técnicas de modulação.

### Teste 2 — Comparação de desempenho das modulações

O segundo teste avalia quantitativamente o desempenho das três técnicas de modulação em diferentes níveis de ruído.

Para garantir uma comparação controlada, as três técnicas utilizam:

- A mesma taxa de bits.
- A mesma codificação de linha Manchester.
- O mesmo modelo de canal AWGN.
- A mesma energia média por bit de informação.
- Os mesmos valores de SNR.

Foram transmitidos 100.000 bits aleatórios para cada valor de SNR, variando de -20 dB a -6 dB, em intervalos de 2 dB.

A principal métrica utilizada foi a taxa de erro de bits (BER), calculada pela proporção entre o número de bits recebidos incorretamente e o número total de bits transmitidos.

#### Resultados de BER

| SNR (dB) | BASK | BFSK | BPSK |
|---:|---:|---:|---:|
| -20 | 0.242810 | 0.238060 | 0.161040 |
| -18 | 0.188950 | 0.185750 | 0.104950 |
| -16 | 0.129810 | 0.130310 | 0.056720 |
| -14 | 0.079320 | 0.078360 | 0.023190 |
| -12 | 0.038390 | 0.037580 | 0.006150 |
| -10 | 0.012600 | 0.012350 | 0.000690 |
| -8 | 0.002400 | 0.002450 | 0.000030 |
| -6 | 0.000190 | 0.000110 | 0.000000 |

**Comparação da BER**

O gráfico compara a taxa de erro de bits das três técnicas em função do SNR.

![Comparação da BER](results/test_2_simulation/ber_comparison.png)

Os resultados mostram que:

- **BPSK apresentou a menor BER em todos os níveis de SNR avaliados.** Isso indica maior robustez contra o ruído Gaussiano nas condições utilizadas no experimento.
- **BASK e BFSK apresentaram desempenhos bastante semelhantes.** As diferenças entre suas taxas de erro foram pequenas ao longo da faixa analisada.
- **O aumento do SNR reduziu a BER das três técnicas.** Com menos ruído em relação à potência do sinal, a recuperação dos bits tornou-se mais confiável.
- **Em níveis mais altos de SNR, as diferenças práticas entre as técnicas diminuíram.** Isso ocorre porque todas passaram a apresentar taxas de erro muito baixas.

O valor de BER igual a zero observado para BPSK em -6 dB significa que nenhum erro foi encontrado nos 100.000 bits transmitidos naquele experimento. Isso não significa que a probabilidade real de erro seja exatamente zero.

#### Validação dos resultados teóricos

Além da simulação, foram calculadas curvas teóricas de BER para as três técnicas. A comparação entre os resultados experimentais e teóricos permite verificar se o comportamento observado está de acordo com o esperado matematicamente.

As curvas apresentam tendências consistentes: a BER diminui com o aumento do SNR, e BPSK apresenta vantagem sobre BASK e BFSK nas condições avaliadas.

**BASK — BER experimental e teórica**

![Validação teórica da BER para BASK](results/test_2_simulation/ber_validation_bask.png)

**BFSK — BER experimental e teórica**

![Validação teórica da BER para BFSK](results/test_2_simulation/ber_validation_bfsk.png)

**BPSK — BER experimental e teórica**

![Validação teórica da BER para BPSK](results/test_2_simulation/ber_validation_bpsk.png)

#### Eficiência espectral

Também foi analisada a eficiência espectral, expressa em bits por segundo por Hertz (bits/s/Hz). Essa métrica relaciona a taxa de transmissão de informação à largura de banda estimada do sinal.

| Modulação | Largura de banda estimada | Eficiência espectral |
|---|---:|---:|
| BASK | 4 kHz | 0,25 bits/s/Hz |
| BFSK | 6 kHz | 0,17 bits/s/Hz |
| BPSK | 4 kHz | 0,25 bits/s/Hz |

**Comparação da eficiência espectral**

![Eficiência espectral das modulações](results/test_2_simulation/spectral_efficiency.png)

BASK e BPSK apresentaram a mesma eficiência espectral estimada, enquanto BFSK exigiu uma largura de banda maior devido à utilização de duas frequências distintas.

Esses valores são estimativas baseadas na largura do lóbulo principal do espectro dos pulsos utilizados, e não representam uma medição rigorosa de toda a largura de banda ocupada pelo sinal.

### Premissas e limitações do experimento

Os resultados devem ser interpretados considerando as simplificações adotadas no simulador.

**Modelo de canal:** o sistema utiliza exclusivamente um canal AWGN. Esse modelo representa ruído aleatório aditivo, mas não contempla outros fenômenos comuns em canais reais, como interferência de outros transmissores, propagação por múltiplos caminhos, desvanecimento (fading) e atenuação variável.

**Sincronização ideal:** embora Manchester proporcione transições regulares que facilitam a recuperação do relógio, o simulador não implementa um mecanismo real de recuperação de clock. O receptor assume que conhece os instantes de início dos bits e dos chips. Da mesma forma, as frequências e referências de fase das portadoras são consideradas perfeitamente sincronizadas entre transmissor e receptor. Sistemas reais utilizam técnicas como preâmbulos, circuitos Phase-Locked Loop (PLL) e Clock and Data Recovery (CDR) para estimar e manter a sincronização.

**Componentes ideais:** não são consideradas limitações de hardware, distorções de amplificadores, oscilações de frequência ou outras imperfeições físicas dos equipamentos.

**Codificação de linha:** todas as técnicas utilizam Manchester, mantendo a codificação constante para isolar a comparação entre as modulações. Manchester facilita a recuperação do relógio, mas aumenta a taxa de símbolos em relação à quantidade de bits de informação. Ela não deve ser confundida com um código de correção de erros.

**Definição de SNR:** o SNR é calculado a partir da potência média do sinal transmitido e da potência média do ruído adicionado. Portanto, os valores apresentados correspondem à definição utilizada nesta simulação e não devem ser comparados diretamente com métricas como SINR, Eb/N0 ou OSNR sem considerar suas respectivas definições e larguras de banda de referência.

**Quantidade de bits:** a BER experimental é estimada a partir de 100.000 bits por valor de SNR. Consequentemente, valores muito baixos de BER podem apresentar variações estatísticas, e uma medição sem erros não comprova que a probabilidade real de erro seja nula.

### Conclusão

Nas condições avaliadas, BPSK apresentou o melhor desempenho em relação à taxa de erro de bits, enquanto BASK e BFSK tiveram resultados semelhantes. Em contrapartida, BASK e BPSK apresentaram maior eficiência espectral estimada do que BFSK.

Os experimentos demonstram que não existe apenas uma métrica relevante para avaliar uma técnica de modulação. A escolha envolve um compromisso entre confiabilidade da transmissão, largura de banda, requisitos de potência e complexidade de implementação.

Embora BPSK tenha apresentado a menor BER neste simulador, não é possível concluir que seja universalmente a melhor técnica. O experimento considera um canal AWGN e condições ideais de transmissão e recepção. Em sistemas reais, fatores como interferência, desvanecimento, sincronização e limitações de hardware podem alterar o desempenho relativo das modulações.

Assim, a principal conclusão é que **o desempenho de uma técnica de modulação depende das características do canal de comunicação e dos requisitos do sistema**, e não somente de sua taxa de erro em um cenário idealizado.

### Conclusão

Nas condições avaliadas, BPSK apresentou o melhor desempenho em relação à taxa de erro de bits, enquanto BASK e BFSK tiveram resultados semelhantes. Em contrapartida, BASK e BPSK apresentaram maior eficiência espectral estimada do que BFSK.

Os experimentos demonstram que não existe apenas uma métrica relevante para avaliar uma técnica de modulação. A escolha envolve um compromisso entre confiabilidade da transmissão, largura de banda, requisitos de potência e complexidade de implementação.

Embora BPSK tenha apresentado a menor BER neste simulador, não é possível concluir que seja universalmente a melhor técnica. O experimento considera um canal AWGN e condições ideais de transmissão e recepção. Em sistemas reais, fatores como interferência, desvanecimento, sincronização e limitações de hardware podem alterar o desempenho relativo das modulações.

Assim, a principal conclusão é que **o desempenho de uma técnica de modulação depende das características do canal de comunicação e dos requisitos do sistema**, e não somente de sua taxa de erro em um cenário idealizado.


## Contexto Acadêmico

Desenvolvido como trabalho prático individual para a disciplina de Redes de Computadores, abordando codificação de linha, modulação digital, canais de transmissão com ruído, demodulação, análise de BER e eficiência espectral.
