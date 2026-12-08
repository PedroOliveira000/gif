# 🎞️ GIF Maker

Script em Python que transforma uma sequência de imagens em um **GIF animado**, direto pelo terminal.

Você informa os nomes das imagens e o nome do GIF final, e o programa gera o arquivo pronto.

---

## 📋 Índice

- [Como funciona](#-como-funciona)
- [Requisitos](#-requisitos)
- [Instalação](#-instalação)
- [Como usar](#-como-usar)
- [Exemplo completo](#-exemplo-completo)
- [Configurações do GIF](#-configurações-do-gif)
- [Problemas comuns](#-problemas-comuns)

---

## ⚙️ Como funciona

O projeto tem um único arquivo, `gif.py`, que segue estes passos:

1. Pede ao usuário os **nomes das imagens**, separados por vírgula.
2. Pede o **nome do arquivo GIF** que será criado.
3. Lê cada imagem com a biblioteca [`imageio`](https://imageio.readthedocs.io/).
4. Junta todas as imagens, na ordem informada, em um único GIF animado.
5. Salva o resultado como `<nome>.gif` na pasta onde o script foi executado.

---

## 🧰 Requisitos

- **Python 3.9 ou superior** (o projeto foi desenvolvido com Python 3.12)
- As bibliotecas:
  - [`imageio`](https://pypi.org/project/imageio/): leitura das imagens e criação do GIF
  - [`numpy`](https://pypi.org/project/numpy/): usada internamente pelo `imageio`
  - [`pillow`](https://pypi.org/project/pillow/): suporte aos formatos de imagem (PNG, JPG etc.)

---

## 📦 Instalação

**1. Clone o repositório**

```bash
git clone https://github.com/PedroOliveira000/gif.git
cd gif
```

**2. Crie e ative um ambiente virtual** (recomendado)

```bash
python3 -m venv venv
```

Ativando:

| Sistema | Comando |
|---|---|
| Linux / macOS | `source venv/bin/activate` |
| Windows (PowerShell) | `venv\Scripts\Activate.ps1` |
| Windows (CMD) | `venv\Scripts\activate.bat` |

**3. Instale as dependências**

```bash
pip install imageio numpy pillow
```

---

## 🚀 Como usar

**1.** Coloque as imagens que deseja animar **na mesma pasta** do `gif.py`
(ou use o caminho completo de cada uma).

**2.** Execute o script:

```bash
python gif.py
```

**3.** Responda às duas perguntas:

```
Digite o nome das imagens separadas por vírgula: foto1.png, foto2.png, foto3.png
Digite o nome do arquivo gif: meu_gif
```

**4.** Pronto! O arquivo `meu_gif.gif` será criado na pasta atual.

### ⚠️ Regras importantes

- Separe os nomes com **vírgula seguida de espaço** (`", "`).
  ✅ `foto1.png, foto2.png`  ❌ `foto1.png,foto2.png`
- Informe o nome do GIF **sem a extensão**: o `.gif` é adicionado automaticamente.
- Todas as imagens precisam ter **exatamente o mesmo tamanho** (largura × altura) e o mesmo número de canais de cor.
- A **ordem** em que você digita as imagens é a ordem dos quadros no GIF.

---

## 💡 Exemplo completo

Estrutura da pasta antes de rodar:

```
gif/
├── gif.py
├── frame1.png
├── frame2.png
└── frame3.png
```

Execução:

```
$ python gif.py
Digite o nome das imagens separadas por vírgula: frame1.png, frame2.png, frame3.png
Digite o nome do arquivo gif: animacao
```

Resultado:

```
gif/
├── gif.py
├── frame1.png
├── frame2.png
├── frame3.png
└── animacao.gif   ← novo arquivo
```

---

## 🎛️ Configurações do GIF

Os parâmetros ficam na última linha do `gif.py`:

```python
iio.imwrite(f'{nome}.gif', final, duration=500, loop=0)
```

| Parâmetro | Valor atual | O que faz |
|---|---|---|
| `duration` | `500` | Tempo de cada quadro, em **milissegundos** (500 = meio segundo). Valores menores deixam o GIF mais rápido. |
| `loop` | `0` | Número de repetições. `0` significa **loop infinito**. |

Para alterar a velocidade, basta mudar o `duration`. Por exemplo, `duration=200` deixa a animação 2,5× mais rápida.

---

## 🛠️ Problemas comuns

| Mensagem de erro | Causa provável | Solução |
|---|---|---|
| `Ocorreu um erro: No such file or directory` | O nome ou caminho da imagem está errado | Confira o nome (incluindo a extensão) e se a imagem está na pasta certa |
| `ValueError: all input arrays must have the same shape` | As imagens têm tamanhos diferentes | Redimensione todas para a mesma largura e altura |
| `ValueError: need at least one array to stack` | Nenhuma imagem foi lida, geralmente por separar os nomes só com `,` sem espaço, ou por arquivo inexistente | Use `", "` como separador e verifique os nomes |
| `ModuleNotFoundError: No module named 'imageio'` | Dependências não instaladas ou ambiente virtual não ativado | Ative o ambiente virtual e rode `pip install imageio numpy pillow` |
