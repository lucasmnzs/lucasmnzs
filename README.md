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
  <img src="https://img.shields.io/badge/Cloudflare%20Workers-F38020?style=for-the-badge&logo=cloudflare&logoColor=white" alt="Cloudflare Workers" />
</p>

Cinco agentes de IA atendem as reclamações de uma loja fictícia, com 21 regras. No jogo, você decide os mesmos casos e vê se acerta mais que eles.

- **Dois gestores e três executores**, organizados com **LangGraph**; os casos difíceis vão para uma pessoa
- **Conferência por código** dos prazos e dos valores
- Prova com **135 casos novos**: a equipe acertou 115, contra 56 de um agente só com o mesmo modelo (Qwen3 4B, no computador)
- Desafio **"Tente enganar a equipe"**: você escreve a reclamação e os agentes respondem ao vivo na nuvem (Gemma 4, com acerto ainda não medido)

### [Leitor de editais com citação](https://github.com/lucasmnzs/leitor-de-editais) (RAG)

<p>
  <a href="https://rag-project-edital-reader.streamlit.app/"><img src="https://img.shields.io/badge/App-abrir-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Abrir o aplicativo" /></a>
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/Cloudflare%20Workers%20AI-F38020?style=for-the-badge&logo=cloudflare&logoColor=white" alt="Cloudflare Workers AI" />
</p>

Aplicativo que responde perguntas sobre editais públicos de licitação e mostra a página e a frase de onde tirou a resposta.

- **Roteamento por regras**: valor e datas saem de uma tabela, sem IA; regras e exigências passam pelo **RAG**
- **Conferência por código** dos números e dos trechos citados
- Prova com **100 perguntas e gabarito**: 39 de 49 respostas de texto certas e completas nas perguntas de ajuste; o teste final ainda não rodou
- Duas versões, com custo zero: **online** (Gemma 4) e **no computador** (Qwen3, pelo Ollama)

### [Previsão de reinternação hospitalar em 30 dias](https://github.com/lucasmnzs/Projeto-final-MBA) (LightGBM)

<p>
  <a href="https://github.com/lucasmnzs/Projeto-final-MBA"><img src="https://github-readme-stats.vercel.app/api/pin/?username=lucasmnzs&repo=Projeto-final-MBA&theme=transparent&hide_border=true" alt="Repositório Projeto-final-MBA" /></a>
</p>

<p>
  <a href="https://reinternacao-diabetes-api.onrender.com/docs"><img src="https://img.shields.io/badge/API-em%20produ%C3%A7%C3%A3o-2ea44f?style=for-the-badge&logo=fastapi&logoColor=white" alt="API em produção" /></a>
  <img src="https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white" alt="Docker" />
  <img src="https://img.shields.io/badge/Render-46E3B7?style=for-the-badge&logo=render&logoColor=black" alt="Render" />
</p>

Projeto final do MBA, um estudo acadêmico com base histórica pública (UCI, ~100 mil internações). O modelo estima, no momento da alta, o risco de reinternação de pacientes diabéticos, para priorizar o acompanhamento pós-alta.

- **LightGBM** otimizado com **Optuna**, com validação agrupada por paciente
- Explicação das previsões com **SHAP** e auditoria de viés por sexo, idade e raça
- **API em FastAPI + Docker**, publicada no Render ([documentação interativa](https://reinternacao-diabetes-api.onrender.com/docs))
- AUC-ROC de 0,66 no teste e impacto financeiro **estimado sob premissas** da literatura

## 📁 Outros projetos

| Projeto | O que é | Stack |
|---|---|---|
| [Statistics_graduation_final_project](https://github.com/lucasmnzs/Statistics_graduation_final_project) | TCC em Estatística: SVM para detecção de câncer de mama | R, R Markdown |
| [Projects_MBA](https://github.com/lucasmnzs/Projects_MBA) | Projetos do MBA: análises exploratórias, testes estatísticos, web apps, regressões, agrupamentos, classificações e até redes neurais | Python, pandas, Streamlit |

## 🛠️ Stack

<p>
  <img src="https://skillicons.dev/icons?i=py,r,latex,postgres,html,powershell,fastapi,selenium,postman" alt="Python, R, LaTeX, PostgreSQL, HTML, PowerShell, FastAPI, Selenium, Postman" /><br>
  <img src="https://skillicons.dev/icons?i=docker,aws,vercel,netlify,linux" alt="Docker, AWS, Vercel, Netlify, Linux" /><br>
  <img src="https://skillicons.dev/icons?i=git,github,gitlab,bitbucket,vscode,obsidian,blender,discord" alt="Git, GitHub, GitLab, Bitbucket, VS Code, Obsidian, Blender, Discord" />
</p>

<p>
  <img src="https://img.shields.io/badge/Power%20BI-F2C811?style=for-the-badge&logo=data:image/svg%2bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI+PHJlY3QgeD0iMyIgeT0iMTIiIHdpZHRoPSI0IiBoZWlnaHQ9IjkiIHJ4PSIxIiBmaWxsPSIjMDAwIi8+PHJlY3QgeD0iMTAiIHk9IjciIHdpZHRoPSI0IiBoZWlnaHQ9IjE0IiByeD0iMSIgZmlsbD0iIzAwMCIvPjxyZWN0IHg9IjE3IiB5PSIzIiB3aWR0aD0iNCIgaGVpZ2h0PSIxOCIgcng9IjEiIGZpbGw9IiMwMDAiLz48L3N2Zz4=&logoColor=black" alt="Power BI" />
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit" />
  <img src="https://img.shields.io/badge/Apache%20Airflow-017CEE?style=for-the-badge&logo=apacheairflow&logoColor=white" alt="Apache Airflow" />
  <img src="https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white" alt="scikit-learn" />
  <img src="https://img.shields.io/badge/Overleaf-47A141?style=for-the-badge&logo=overleaf&logoColor=white" alt="Overleaf" /><br>
  <img src="https://img.shields.io/badge/Machine%20Learning-30363D?style=for-the-badge" alt="Machine Learning" />
  <img src="https://img.shields.io/badge/Data%20Science-30363D?style=for-the-badge" alt="Data Science" />
  <img src="https://img.shields.io/badge/ETL-30363D?style=for-the-badge" alt="ETL" />
</p>

**Linguagens:** Python · R · SQL · DAX<br>
**Dados e BI:** Power BI · Streamlit · Apache Airflow · ETL/ELT · Star Schema · Data Quality<br>
**Machine learning e MLOps:** scikit-learn · LightGBM · Optuna · SHAP · FastAPI · Docker · pytest · Git/CI-CD<br>
**Estatística:** análise exploratória · regressão · análise multivariada · testes de hipótese · desenho de teste A/B · delineamento de experimentos · inferência bayesiana · séries temporais

## 📈 Atividade no GitHub

<p align="center">
  <img src="metrics/languages.svg" alt="Linguagens mais usadas e usadas recentemente" /><br>
  <img src="metrics/isocalendar.svg" alt="Calendário de contribuições em 3D" />
</p>

## 📫 Contato

<p>
  <a href="https://www.linkedin.com/in/olucasmnzs" title="LinkedIn"><img src="https://skillicons.dev/icons?i=linkedin" alt="LinkedIn" /></a>
  <a href="mailto:lucca-menezes@hotmail.com" title="Email"><img src="https://skillicons.dev/icons?i=gmail" alt="Email" /></a>
  <a href="https://lucas-menezes.netlify.app/" title="Portfólio"><img src="https://skillicons.dev/icons?i=netlify" alt="Portfólio" /></a>
</p>

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0f2027,50:203a43,100:2c5364&height=100&section=footer" width="100%" alt="" />
