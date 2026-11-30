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
git clone URL_DO_SEU_REPOSITORIO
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

Os experimentos permitem comparar as três técnicas de modulação em relação à resistência ao ruído e à eficiência espectral.

Os resultados da simulação mostram que a BPSK apresenta uma BER menor que BASK e BFSK nas condições de energia equivalente modeladas. BASK e BFSK apresentam desempenhos semelhantes em termos de BER nesta implementação.

BASK e BPSK também apresentam maior eficiência espectral que BFSK, considerando as estimativas de largura de banda utilizadas no projeto.

Esses resultados ilustram o compromisso entre confiabilidade e eficiência no uso da largura de banda em sistemas de comunicação digital.

## Contexto Acadêmico

Desenvolvido como trabalho prático individual para a disciplina de Redes de Computadores, abordando codificação de linha, modulação digital, canais de transmissão com ruído, demodulação, análise de BER e eficiência espectral.
