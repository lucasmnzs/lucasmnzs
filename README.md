<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:0f2027,50:203a43,100:2c5364&height=200&section=header&text=Lucas%20Menezes&fontSize=48&fontColor=ffffff&fontAlignY=36&desc=Cientista%20e%20Engenheiro%20de%20Dados&descSize=20&descAlignY=58" alt="Lucas Menezes · Cientista e Engenheiro de Dados" width="100%" />
</p>

# Olá, sou o Lucas Menezes 👋

***Cientista e Engenheiro de Dados*** | **Estatístico** (UnB) · MBA em Data Science e IA (TripleTen) · Brasília, DF

Comecei em estágio de TI/PMO e processos e atuo com Dados desde 2020. Hoje, na **MetaLink Digital**, construo pipelines, dashboards e modelos que ajudam diretores a tomar decisões nos setores de energia, infraestrutura, governo e saúde. O que mais gosto de fazer é transformar problemas ambíguos em soluções que o negócio de fato usa.

- Mais de 30 dashboards executivos em Power BI entregues em consultoria
- Automação de relatórios em Streamlit, com economia estimada de cerca de 50 horas de trabalho manual por mês
- Machine learning de ponta a ponta: do notebook à API em produção

## 🚀 Projetos em destaque

### [Equipe de agentes de IA para atendimento](https://github.com/lucasmnzs/Estruturacao-de-Agentes-LangChain-LangGraph) (LangGraph e IA local)

<p>
  <a href="https://estruturacao-de-agentes-langchain-langgraph.lucca-menezes.workers.dev/"><img src="https://img.shields.io/badge/Jogo-jogar-8A2BE2?style=for-the-badge" alt="Abrir o jogo" /></a>
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/LangGraph-1C3C3C?style=for-the-badge&logo=langgraph&logoColor=white" alt="LangGraph" />
  <img src="https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white" alt="LangChain" />
  <img src="https://img.shields.io/badge/Ollama-000000?style=for-the-badge&logo=ollama&logoColor=white" alt="Ollama" />
  <img src="https://img.shields.io/badge/Elasticsearch-005571?style=for-the-badge&logo=elasticsearch&logoColor=white" alt="Elasticsearch" />
  <img src="https://img.shields.io/badge/Cloudflare%20Workers-F38020?style=for-the-badge&logo=cloudflare&logoColor=white" alt="Cloudflare Workers" />
</p>

Cinco agentes de IA atendem as reclamações de uma loja fictícia, com 21 regras. No jogo, você decide os mesmos casos e vê se acerta mais que eles.

- **Dois gestores e três executores**, organizados com **LangGraph**; os casos difíceis vão para uma pessoa
- **Conferência por código** dos prazos e dos valores
- Prova com **135 casos novos**: a equipe acertou 115, contra 56 de um agente só com o mesmo modelo (Qwen3 4B, no computador)
- Desafio **"Tente enganar a equipe"**: você escreve a reclamação e os agentes respondem ao vivo na nuvem (Gemma 4, com acerto ainda não medido)

### [Ensine sua mão: um violão no ar](https://github.com/lucasmnzs/knn-air-guitar) (KNN)

<p>
  <a href="https://knn-air-guitar.lucca-menezes.workers.dev/"><img src="https://img.shields.io/badge/Site-tocar%20viol%C3%A3o-8A2BE2?style=for-the-badge" alt="Tocar violão no site" /></a>
  <img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black" alt="JavaScript" />
  <img src="https://img.shields.io/badge/MediaPipe-0097A7?style=for-the-badge&logo=mediapipe&logoColor=white" alt="MediaPipe" />
  <img src="https://img.shields.io/badge/KNN-feito%20do%20zero-BF3118?style=for-the-badge" alt="KNN feito do zero" />
  <img src="https://img.shields.io/badge/Cloudflare%20Workers-F38020?style=for-the-badge&logo=cloudflare&logoColor=white" alt="Cloudflare Workers" />
</p>

Toque violão no ar pela webcam: você inventa uma posição de mão para cada acorde, e o programa aprende na hora.

- **KNN escrito do zero**: os 5 exemplos mais parecidos votam no acorde; sem um parecido ou sem maioria, ele responde "não reconheci"
- **Uma mão faz o acorde, a outra toca as cordas**; uma rede pronta do Google (MediaPipe) acha 21 pontos em cada mão
- **Som calculado por fórmula**, sem gravação: 24 acordes, maiores e menores
- **Roda dentro do navegador**: a imagem da câmera não sai do aparelho e o custo é zero
- Limite conhecido: a taxa de acerto ainda não foi medida

### [Que raça é essa?](https://github.com/lucasmnzs/cnn-pet-breed-detector) (Redes Neurais)

<p>
  <a href="https://que-raca-e-essa.lucca-menezes.workers.dev/"><img src="https://img.shields.io/badge/Site-testar%20com%20uma%20foto-8A2BE2?style=for-the-badge" alt="Testar com uma foto" /></a>
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white" alt="PyTorch" />
  <img src="https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white" alt="scikit-learn" />
  <img src="https://img.shields.io/badge/ONNX-005CED?style=for-the-badge&logo=onnx&logoColor=white" alt="ONNX" />
  <img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black" alt="JavaScript" />
</p>

Envie a foto de um cão ou gato e uma rede neural diz a raça, entre 37, ou admite que não reconheceu.

- **Transferência de aprendizado**: aproveita uma rede pronta (EfficientNet-B0) e treina só a camada final
- **93% de acerto** em 3.669 fotos que a rede nunca tinha visto; a raça certa está entre as três primeiras em 99,2%
- **Roda dentro do navegador**, com ONNX: a foto não sai do aparelho e o custo é zero
- Limite conhecido: com raças fora da lista, o "não reconheci" barrou 27 de 44

### [Leitor de editais com citação](https://github.com/lucasmnzs/RAG-leitor-de-editais) (RAG)

<p>
  <a href="https://rag-project-edital-reader.streamlit.app/"><img src="https://img.shields.io/badge/App-abrir-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Abrir o aplicativo" /></a>
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/Cloudflare%20Workers%20AI-F38020?style=for-the-badge&logo=cloudflare&logoColor=white" alt="Cloudflare Workers AI" />
  <img src="https://img.shields.io/badge/Ollama-000000?style=for-the-badge&logo=ollama&logoColor=white" alt="Ollama" />
  <img src="https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white" alt="SQLite" />
</p>

Aplicativo que responde perguntas sobre editais públicos de licitação e mostra a página e a frase de onde tirou a resposta.

- **Roteamento por regras**: valor e datas saem de uma tabela, sem IA; regras e exigências passam pelo **RAG**
- **Conferência por código** dos números e dos trechos citados
- Prova com **100 perguntas e gabarito**: 39 de 49 respostas de texto certas e completas nas perguntas de ajuste; o teste final ainda não rodou
- Duas versões, com custo zero: **online** (Gemma 4) e **no computador** (Qwen3, pelo Ollama)

### [Previsão de reinternação hospitalar em 30 dias](https://github.com/lucasmnzs/Projeto-final-MBA) (LightGBM)

<p>
  <a href="https://reinternacao-diabetes-api.onrender.com/docs"><img src="https://img.shields.io/badge/API-em%20produ%C3%A7%C3%A3o-2ea44f?style=for-the-badge&logo=fastapi&logoColor=white" alt="API em produção" /></a>
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/LightGBM-02569B?style=for-the-badge" alt="LightGBM" />
  <img src="https://img.shields.io/badge/Optuna-1D5FA6?style=for-the-badge&logo=optuna&logoColor=white" alt="Optuna" />
  <img src="https://img.shields.io/badge/SHAP-FF0051?style=for-the-badge" alt="SHAP" />
  <img src="https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white" alt="Docker" />
  <img src="https://img.shields.io/badge/Render-46E3B7?style=for-the-badge&logo=render&logoColor=black" alt="Render" />
</p>

Projeto final do MBA, um estudo acadêmico com base histórica pública (UCI, ~100 mil internações). O modelo estima, no momento da alta, o risco de reinternação de pacientes diabéticos, para priorizar o acompanhamento pós-alta.

- **LightGBM** otimizado com **Optuna**, com validação agrupada por paciente
- Explicação das previsões com **SHAP** e auditoria de viés por sexo, idade e raça
- **API em FastAPI + Docker**, publicada no Render ([documentação interativa](https://reinternacao-diabetes-api.onrender.com/docs))
- AUC-ROC de 0,66 no teste e impacto financeiro **estimado sob premissas** da literatura

## 🧩 Skills para o Claude Code

Skills ensinam uma IA a seguir um método. Estas são as que eu criei, abertas e gratuitas:

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/lucasmnzs/anti-hacking-system"><img src="https://raw.githubusercontent.com/lucasmnzs/anti-hacking-system/main/docs/img/capa.gif" width="100%" alt="Anti-Hacking System: ataques em pixel art batem em um escudo" /></a>
      <h3><a href="https://github.com/lucasmnzs/anti-hacking-system">Anti-Hacking System</a></h3>
      <p>Acha as brechas de segurança de um app, monta o plano e corrige. Cada correção só vale depois que o ataque que funcionava passa a falhar.</p>
      <p><b>21 pontos conferidos</b> · 11 defesas e 10 extensões</p>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/lucasmnzs/performance-pitstop"><img src="https://raw.githubusercontent.com/lucasmnzs/performance-pitstop/main/docs/capa.svg" width="100%" alt="Performance Pitstop: um carro para no box e troca uma roda" /></a>
      <h3><a href="https://github.com/lucasmnzs/performance-pitstop">Performance Pitstop</a></h3>
      <p>Descobre por que um app está lento e conserta uma coisa por vez, com medida de antes e depois.</p>
      <p><b>31 ajustes conferidos</b> · da tela ao banco de dados</p>
    </td>
  </tr>
</table>

## 📁 Outros projetos

| Projeto | O que é | Stack |
|---|---|---|
| [portfolio-lucas](https://github.com/lucasmnzs/portfolio-lucas) | Meu [site pessoal](https://lucas-menezes.netlify.app/), em português e inglês, com animações 3D | HTML, CSS, JavaScript, Three.js, Netlify |
| [Statistics_graduation_final_project](https://github.com/lucasmnzs/Statistics_graduation_final_project) | TCC em Estatística: SVM para detecção de câncer de mama | R, R Markdown |
| [Projects_MBA](https://github.com/lucasmnzs/Projects_MBA) | Projetos do MBA: análises exploratórias, testes estatísticos e um web app | Python, pandas, Plotly, Streamlit |

## 🛠️ Stack

**Linguagens**

<p>
  <img src="https://skillicons.dev/icons?i=py,r,js,html,css,powershell,latex" alt="Python, R, JavaScript, HTML, CSS, PowerShell, LaTeX" />
</p>

**IA e machine learning**

<p>
  <img src="https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white" alt="PyTorch" />
  <img src="https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white" alt="scikit-learn" />
  <img src="https://img.shields.io/badge/LightGBM-02569B?style=for-the-badge" alt="LightGBM" />
  <img src="https://img.shields.io/badge/Optuna-1D5FA6?style=for-the-badge&logo=optuna&logoColor=white" alt="Optuna" />
  <img src="https://img.shields.io/badge/SHAP-FF0051?style=for-the-badge" alt="SHAP" />
  <img src="https://img.shields.io/badge/ONNX-005CED?style=for-the-badge&logo=onnx&logoColor=white" alt="ONNX" />
  <img src="https://img.shields.io/badge/MediaPipe-0097A7?style=for-the-badge&logo=mediapipe&logoColor=white" alt="MediaPipe" />
  <img src="https://img.shields.io/badge/LangGraph-1C3C3C?style=for-the-badge&logo=langgraph&logoColor=white" alt="LangGraph" />
  <img src="https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white" alt="LangChain" />
  <img src="https://img.shields.io/badge/Ollama-000000?style=for-the-badge&logo=ollama&logoColor=white" alt="Ollama" />
  <img src="https://img.shields.io/badge/Claude%20Code-D97757?style=for-the-badge&logo=claude&logoColor=white" alt="Claude Code" />
</p>

**Dados e BI**

<p>
  <img src="https://img.shields.io/badge/Power%20BI-F2C811?style=for-the-badge&logo=data:image/svg%2bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI+PHJlY3QgeD0iMyIgeT0iMTIiIHdpZHRoPSI0IiBoZWlnaHQ9IjkiIHJ4PSIxIiBmaWxsPSIjMDAwIi8+PHJlY3QgeD0iMTAiIHk9IjciIHdpZHRoPSI0IiBoZWlnaHQ9IjE0IiByeD0iMSIgZmlsbD0iIzAwMCIvPjxyZWN0IHg9IjE3IiB5PSIzIiB3aWR0aD0iNCIgaGVpZ2h0PSIxOCIgcng9IjEiIGZpbGw9IiMwMDAiLz48L3N2Zz4=&logoColor=black" alt="Power BI" />
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit" />
  <img src="https://img.shields.io/badge/Apache%20Airflow-017CEE?style=for-the-badge&logo=apacheairflow&logoColor=white" alt="Apache Airflow" />
  <img src="https://img.shields.io/badge/pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" alt="pandas" />
  <img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white" alt="NumPy" />
  <img src="https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge&logo=plotly&logoColor=white" alt="Plotly" />
  <img src="https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white" alt="Jupyter" />
  <img src="https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white" alt="PostgreSQL" />
  <img src="https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white" alt="SQLite" />
  <img src="https://img.shields.io/badge/Elasticsearch-005571?style=for-the-badge&logo=elasticsearch&logoColor=white" alt="Elasticsearch" />
  <img src="https://img.shields.io/badge/Kibana-005571?style=for-the-badge&logo=kibana&logoColor=white" alt="Kibana" />
</p>

**APIs, nuvem e automação**

<p>
  <img src="https://skillicons.dev/icons?i=fastapi,docker,aws,cloudflare,vercel,netlify,linux,githubactions,selenium,postman" alt="FastAPI, Docker, AWS, Cloudflare, Vercel, Netlify, Linux, GitHub Actions, Selenium, Postman" /><br>
  <img src="https://img.shields.io/badge/Render-46E3B7?style=for-the-badge&logo=render&logoColor=black" alt="Render" />
</p>

**Ferramentas**

<p>
  <img src="https://skillicons.dev/icons?i=git,github,gitlab,bitbucket,vscode,obsidian,blender,discord" alt="Git, GitHub, GitLab, Bitbucket, VS Code, Obsidian, Blender, Discord" /><br>
  <img src="https://img.shields.io/badge/Overleaf-47A141?style=for-the-badge&logo=overleaf&logoColor=white" alt="Overleaf" />
  <img src="https://img.shields.io/badge/pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white" alt="pytest" />
</p>

**Dados e BI:** SQL · DAX · ETL/ELT · Star Schema · Data Quality<br>
**IA:** RAG · agentes de IA · redes neurais · transferência de aprendizado · avaliação de modelos<br>
**MLOps:** API em produção · contêineres · testes automáticos · CI/CD<br>
**Estatística:** análise exploratória · regressão · análise multivariada · testes de hipótese · desenho de teste A/B · delineamento de experimentos · inferência bayesiana · séries temporais

## 📈 Atividade no GitHub

<p align="center">
  <img src="metrics/languages.svg" alt="Linguagens do meu código nos repositórios públicos" /><br>
  <img src="metrics/isocalendar.svg" alt="Calendário de contribuições em 3D" />
</p>

## 📫 Contato

<p>
  <a href="https://www.linkedin.com/in/olucasmnzs" title="LinkedIn"><img src="https://skillicons.dev/icons?i=linkedin" alt="LinkedIn" /></a>
  <a href="mailto:lucca-menezes@hotmail.com" title="Email"><img src="https://skillicons.dev/icons?i=gmail" alt="Email" /></a>
  <a href="https://lucas-menezes.netlify.app/" title="Portfólio"><img src="https://skillicons.dev/icons?i=netlify" alt="Portfólio" /></a>
</p>

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0f2027,50:203a43,100:2c5364&height=100&section=footer" width="100%" alt="" />
