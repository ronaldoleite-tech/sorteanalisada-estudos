# Sorte Analisada — Estudos de Estatística, Combinatória e Machine Learning na Mega-Sena

> ## ⚠️ Aviso importante
> Os arquivos deste repositório têm finalidade **exclusivamente educativa e de estudo** sobre programação em Python, análise exploratória de dados, combinatória e aprendizado de máquina.
>
> - **Não conferem vantagem alguma** e **não aumentam nem reduzem a probabilidade** de acerto.
> - Loterias são eventos independentes e aleatórios: **todas as combinações possíveis têm exatamente a mesma chance de serem sorteadas**.
> - **Nenhum algoritmo — inclusive modelos de machine learning — é capaz de prever sorteios futuros.**
> - Loterias são destinadas a maiores de 18 anos. Jogue com responsabilidade.

Projeto vinculado ao site [sorteanalisada.com.br](https://sorteanalisada.com.br) e ao aplicativo **Sorte Analisada Lite**.

---

## 📁 Estrutura do Repositório

| Arquivo | Descrição |
|---|---|
| `mega_sena.txt` | Base histórica dos concursos da Mega-Sena separada por tabulação (`Concurso` e `Bola1` a `Bola6`). Arquivo com 3092 concursos. Utilizar junto com o arquivo: analise_mega_sena_machine_learning.ipynb |
| `analise_mega_sena_com_filtros.ipynb` | Notebook Jupyter que gera combinações aleatórias filtradas por faixas históricas por posição, quantidade de primos, soma total e sequência consecutiva. |
| `analise_mega_sena_machine_learning.ipynb` | Notebook experimental combinando regressão multi-saída (`RandomForestRegressor`, `GradientBoostingRegressor` e `MLPRegressor` com otimização bayesiana via `BayesSearchCV`) e simulação de Monte Carlo. |
| `fechamento.ipynb` | Implementação otimizada com *bitmasks* e algoritmo guloso (*greedy set cover*) para geração de matrizes de fechamento lotérico (ex.: garantia de quadra). ("recomendado até ~20 dezenas") |
| `gerar_combinacoes_mega_sena.ipynb` | Notebook interativo utilizando `itertools.combinations` para gerar e salvar combinações a partir de um conjunto de dezenas informado pelo usuário. É possível gerar todas as combinações da Mega-Sena, caso deseje (50.063.860). Gerar 50 milhões de combinações pode levar alguns minutos. |

> **Nota sobre o universo completo de combinações:** gerar todas as **50.063.860** combinações possíveis de 6 dezenas entre 60 resulta em um arquivo de texto com cerca de **900 MB**, ultrapassando o limite de 100 MB por arquivo do GitHub. Por isso, este repositório disponibiliza apenas o código gerador.

---

## 🚀 Como Executar

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/ronaldoleite-tech/sorteanalisada-estudos.git
   cd sorteanalisada-estudos
   ```

2. **Crie um ambiente virtual (opcional, recomendado):**
   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # Linux/macOS:
   source .venv/bin/activate
   ```

3. **Instale as dependências:**
   ```bash
   pip install numpy pandas scipy scikit-learn scikit-optimize matplotlib seaborn joblib jupyter
   ```
    # !pip install scikit-optimize necessário apenas no Colab/Jupyter.
    
4. **Execute os scripts ou abra os notebooks:**
   ```bash
   
   jupyter notebook
   ```

---

## 📄 Licença

Este projeto está licenciado sob a **Licença MIT** — consulte o arquivo [LICENSE](LICENSE) para mais detalhes. Os códigos são fornecidos *"no estado em que se encontram"*, sem garantias de qualquer natureza.

---

## 🔗 Links

- **Site:** <https://sorteanalisada.com.br>
- **Termos de Uso:** <https://sorteanalisada.com.br/terms>
- **Política de Privacidade:** <https://sorteanalisada.com.br/privacy>