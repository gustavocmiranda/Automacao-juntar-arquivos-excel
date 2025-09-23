## Visão do projeto

Este projeto é uma aplicação de automação desenvolvida para simplificar e agilizar a consolidação de múltiplos arquivos de faturas. A ferramenta foi criada para resolver o desafio comum de unificar, manual e repetitivamente, dados financeiros espalhados por diversos documentos.

Com uma interface gráfica simples construída em Python com Tkinter, o usuário precisa apenas:

Selecionar a pasta de origem contendo os arquivos.

Escolher a pasta de destino para salvar o resultado.

A aplicação lê, combina e exporta todos os dados em um único arquivo consolidado, demonstrando na prática como pequenas automações podem economizar tempo, reduzir erros e aumentar a eficiência em tarefas do dia a dia.


### Arquitetura

![Example architecture image](images/diagrama.png)

## Como rodar o projeto

Para rodar o projeto, certifique-se de ter o **Git** e o **pyenv** instalados. Depois, basta seguir os comandos abaixo no seu terminal.

```bash
# 1. Clone o repositório e entre na pasta
git clone https://github.com/gustavocmiranda/Automacao-juntar-arquivos-excel
cd Automacao-juntar-arquivos-excel

# 2. Instale a versão do Python (definida no .python-version)
pyenv install

# 3. Crie e ative o ambiente virtual
python3 -m venv venv
source venv/bin/activate

# 4. Instale as dependências
pip install -r requirements.txt

# 5. Execute a aplicação
python main.py
```

## Gerando o Executável

Com o ambiente virtual (venv) ativado, siga os passos:

Instale o PyInstaller

```bash
pip install pyinstaller

pyinstaller --name="Consolidador" --windowed --onedir main.py
```

Seu aplicativo final estará pronto para uso na pasta dist/Consolidador.

## Lições aprendidas

O maior aprendizado deste projeto foi a transição da teoria para a prática, ao transformar um problema real do meu estágio em uma solução funcional do zero.

Ficou claro que não são necessárias soluções complexas para gerar um grande impacto. Ao desenvolver a interface, o foco foi na simplicidade e na experiência do usuário final, que precisa de uma ferramenta rápida e intuitiva.

No fim, o projeto consolidou a habilidade mais importante: enxergar em tarefas rotineiras uma oportunidade para aplicar a tecnologia e simplificar o trabalho humano.

## Contato

Fique a vontade para me contactar por Linkedin ou por email!
