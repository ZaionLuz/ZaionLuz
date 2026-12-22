<a href="https://zaionluz.github.io/Portifolio/">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/zaion-banner-mobile.svg" />
    <img src="assets/zaion-banner.svg" alt="Zaion, Dev e Design. Um terminal roda os testes de três sistemas: 39 passando no Rota 304, 53 no BarberManager e 86 no Fantasy Basquete." width="100%" />
  </picture>
</a>

<details open>
<summary><b>Português</b></summary>

<br>

<div align="center">

### Em busca do primeiro estágio em desenvolvimento de software.

Sou **Zaion Araújo**, estudante de **Ciência da Computação no IFCE** (5º período).<br>
Construo sistemas completos, com banco de dados, testes e deploy, em Python, Java e web. Trabalho de forma 100% remota e busco estágio em desenvolvimento.

<img src="assets/disponivel.svg" alt="Aberto a estágio, trabalho remoto" height="32" />

**[Conheça meu trabalho ↗](https://zaionluz.github.io/Portifolio/)**

[![Portfólio](https://img.shields.io/badge/Portf%C3%B3lio-411630?style=for-the-badge&logo=githubpages&logoColor=E3C4F5)](https://zaionluz.github.io/Portifolio/)
[![WhatsApp](https://img.shields.io/badge/WhatsApp-6E3560?style=for-the-badge&logo=whatsapp&logoColor=E3C4F5)](https://wa.me/5588997173005)
[![Gmail](https://img.shields.io/badge/Gmail-8A2E6E?style=for-the-badge&logo=gmail&logoColor=E3C4F5)](mailto:Zaion0301@gmail.com)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-5A2A55?style=for-the-badge&logo=linkedin&logoColor=E3C4F5)](https://www.linkedin.com/in/zaion-araujo)

<sub>🧭 [Sistemas](#sistemas-completos) · [Destaque](#projeto-em-destaque) · [Outros](#outras-formas-de-criar) · [Código](#código-além-da-tela) · [Stack](#o-que-estou-construindo-junto-com-os-projetos) · [Contato](#vamos-conversar-sobre-uma-vaga-de-estágio)</sub>

<br>

<picture>
  <source media="(max-width: 600px)" srcset="assets/numeros-mobile.svg" />
  <img src="assets/numeros.svg" alt="Testes automatizados: 39 no Rota 304, 53 no BarberManager e 86 no Fantasy Basquete, todos passando no CI." width="100%" />
</picture>


</div>

<br>

## Sistemas completos

Projetos com banco de dados, regras de negócio, testes e deploy, feitos de ponta a ponta.

### Rota 304 · Sistema de Mesas

<a href="https://zaionluz.github.io/Portifolio/demos/rota304/index.html"><img src="assets/rota304-demo.webp" alt="Rota 304 em uso: login do garçom com PIN, mapa de mesas, pedido com observação, tela da cozinha e fechamento da conta com PIX" width="100%" /></a>

Mesas e comandas feitas para um restaurante: o garçom lança o pedido pelo celular com PIN, cozinha e bar recebem na hora e o caixa fecha a conta com divisão e PIX.

`16 tabelas` · `72 rotas de API` · `39 testes`

![React](https://img.shields.io/badge/-React-411630?style=flat-square&logo=react&logoColor=E3C4F5) ![Node.js](https://img.shields.io/badge/-Node.js-411630?style=flat-square&logo=nodedotjs&logoColor=E3C4F5) ![TypeScript](https://img.shields.io/badge/-TypeScript-411630?style=flat-square&logo=typescript&logoColor=E3C4F5)

**[Testar no navegador ↗](https://zaionluz.github.io/Portifolio/demos/rota304/index.html)** · [Código](https://github.com/ZaionLuz/Rota304-Sistema)

<br>

### BarberManager · Agenda para Barbearias

<a href="https://github.com/ZaionLuz/barbermanager-web"><img src="assets/barbermanager-demo.webp" alt="BarberManager no ar: o cliente escolhe serviço, barbeiro, dia e horário pelo celular; o painel mostra a agenda do dia e o relatório de faturamento" width="100%" /></a>

SaaS em que cada barbearia tem um endereço próprio e o cliente agenda pelo celular, sem criar conta. Painel com agenda, clientes, relatórios e assinatura pelo Mercado Pago.

`6 tabelas` · `36 rotas` · `53 testes`

[![Testes](https://github.com/ZaionLuz/barbermanager-web/actions/workflows/testes.yml/badge.svg)](https://github.com/ZaionLuz/barbermanager-web/actions/workflows/testes.yml)

![Python](https://img.shields.io/badge/-Python-411630?style=flat-square&logo=python&logoColor=E3C4F5) ![Django](https://img.shields.io/badge/-Django-411630?style=flat-square&logo=django&logoColor=E3C4F5) ![PostgreSQL](https://img.shields.io/badge/-PostgreSQL-411630?style=flat-square&logo=postgresql&logoColor=E3C4F5)

**[Ver no ar ↗](https://barbermanager-yk8b.onrender.com/entrar/)** · [Código](https://github.com/ZaionLuz/barbermanager-web)<br>
<sub>Login de teste: `barber@gmail.com` · `barber123`. Hospedagem gratuita: a primeira abertura pode levar até 1 minuto.</sub>

## Projeto em destaque

<a href="https://github.com/ZaionLuz/ProjetoCartolaNBA">
  <img src="assets/fantasy-demo.webp" alt="Fantasy Basquete rodando: escalação dos jogadores na quadra, capitão, rodada simulada com 197 pontos e ranking" width="100%" />
</a>

### Fantasy Basquete — Basketball Simulator Pro

Um **fantasy de basquete no estilo Cartola** com um simulador de partidas jogada a jogada calibrado com médias reais da NBA. Você monta o time com C$ 100, escala titulares e capitão, os jogos são simulados e cada jogador pontua pelo que fez em quadra. Tem mercado que valoriza e desvaloriza, ligas privadas entre amigos e ranking.

- **App mobile (PWA)** instalável, com modo offline e notificações push.
- **App desktop (PySide6)** com jogo ao vivo animado, estatísticas, temporada e playoffs.
- **Backend FastAPI** com SQLite/PostgreSQL, login seguro, recuperação de senha, Docker e **86 testes automatizados** no GitHub Actions.

![Python](https://img.shields.io/badge/-Python-411630?style=flat-square&logo=python&logoColor=E3C4F5) ![FastAPI](https://img.shields.io/badge/-FastAPI-411630?style=flat-square&logo=fastapi&logoColor=E3C4F5) ![Qt](https://img.shields.io/badge/-PySide6-411630?style=flat-square&logo=qt&logoColor=E3C4F5) ![JavaScript](https://img.shields.io/badge/-JavaScript-411630?style=flat-square&logo=javascript&logoColor=E3C4F5) ![Docker](https://img.shields.io/badge/-Docker-411630?style=flat-square&logo=docker&logoColor=E3C4F5)

**[Testar a demo ↗](https://fantasy-basquete.onrender.com/app/)** · [Ver o projeto no GitHub](https://github.com/ZaionLuz/ProjetoCartolaNBA)<br>
<sub>A demo fica numa hospedagem gratuita: a primeira abertura pode levar até 40 segundos.</sub>

### Outras formas de criar

**Corte & Navalha** — landing page conceitual de barbearia, com temas claro e escuro. O contato é simulado, sem coleta de dados.  
[Experimentar a página ↗](https://zaionluz.github.io/Landing_Demo/) · [GitHub](https://github.com/ZaionLuz/Landing_Demo)

**Dra. Maria Marta Andrade** — site de um consultório odontológico, reunindo tratamentos, localização e acesso ao contato para agendamento.  
[Visitar o site ↗](https://consultorio-odontologico-marta-andrade.pages.dev/)

**Helly Viagens** — identidade visual para um serviço de transporte, com emblema circular e composição em preto e dourado.  
[Ver a identidade no portfólio ↗](https://zaionluz.github.io/Portifolio/#projects)

## Código além da tela

Projetos em que o foco é lógica, estrutura e arquitetura:

- **[BarberManager Desktop](https://github.com/ZaionLuz/BarberManager)**: versão desktop em Java 21 + JavaFX, camadas controller, service e DAO, persistência em MySQL.<br>
  ![Java](https://img.shields.io/badge/-Java-411630?style=flat-square&logo=openjdk&logoColor=E3C4F5) ![MySQL](https://img.shields.io/badge/-MySQL-411630?style=flat-square&logo=mysql&logoColor=E3C4F5)
- **[Calc-Num](https://github.com/ZaionLuz/Calc-Num)**: métodos numéricos: Bisseção, Newton-Raphson, LU, Cholesky e Gauss-Jacobi.<br>
  ![Python](https://img.shields.io/badge/-Python-411630?style=flat-square&logo=python&logoColor=E3C4F5)

<img src="assets/divisor.svg" alt="" width="100%" />

### O que estou construindo junto com os projetos

Minha formação também acontece enquanto desenvolvo. Estou estudando **Python e Java** e aprofundando meu interesse em backend, bancos de dados e automação.

<picture>
  <source media="(max-width: 600px)" srcset="assets/stack-mobile.svg" />
  <img src="assets/stack.svg" alt="Tecnologias que uso. Backend e dados: Python, Django, FastAPI, Node.js, Java, PostgreSQL e MySQL. Front-end: React, TypeScript, JavaScript, HTML e CSS. Ferramentas: Git, GitHub Actions, Docker e Playwright." width="100%" />
</picture>

### No que estou trabalhando agora

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/ZaionLuz/ZaionLuz/output/atividade-mobile-dark.svg" />
  <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/ZaionLuz/ZaionLuz/output/atividade-mobile.svg" />
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/ZaionLuz/ZaionLuz/output/atividade-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/ZaionLuz/ZaionLuz/output/atividade.svg" />
  <img alt="Terminal com git log mostrando meus commits públicos mais recentes em projetos diferentes, com repositório, mensagem e há quanto tempo." src="https://raw.githubusercontent.com/ZaionLuz/ZaionLuz/output/atividade.svg" width="100%" />
</picture>

<br>

<div align="center">

### Vamos conversar sobre uma vaga de estágio?

Se você tem uma oportunidade em desenvolvimento, ou quer trocar uma ideia sobre os projetos, é só chamar.

**[Conversar no LinkedIn](https://www.linkedin.com/in/zaion-araujo)** · **[Fale comigo no WhatsApp](https://wa.me/5588997173005)**<br>
[Zaion0301@gmail.com](mailto:Zaion0301@gmail.com)

<sub>Zaion · Desenvolvimento & Design · Remoto · Brasil</sub>

</div>

</details>

<details>
<summary><b>English</b></summary>

<br>

<div align="center">

### Looking for a first software development internship.

I'm **Zaion Araújo**, a **Computer Science student at IFCE** (5th semester).<br>
I build complete systems with databases, tests and deployment in Python, Java and the web. I work fully remote and I'm looking for a development internship.

<img src="assets/disponivel-en.svg" alt="Open to internships, remote work" height="32" />

**[Explore my work ↗](https://zaionluz.github.io/Portifolio/?lang=en)**

[![Portfolio](https://img.shields.io/badge/Portfolio-411630?style=for-the-badge&logo=githubpages&logoColor=E3C4F5)](https://zaionluz.github.io/Portifolio/?lang=en)
[![WhatsApp](https://img.shields.io/badge/WhatsApp-6E3560?style=for-the-badge&logo=whatsapp&logoColor=E3C4F5)](https://wa.me/5588997173005)
[![Gmail](https://img.shields.io/badge/Gmail-8A2E6E?style=for-the-badge&logo=gmail&logoColor=E3C4F5)](mailto:Zaion0301@gmail.com)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-5A2A55?style=for-the-badge&logo=linkedin&logoColor=E3C4F5)](https://www.linkedin.com/in/zaion-araujo)

<sub>🧭 [Systems](#complete-systems) · [Featured](#featured-project) · [Others](#other-ways-to-create) · [Code](#code-beyond-the-screen) · [Stack](#learning-alongside-the-work) · [Contact](#want-to-talk-about-an-internship)</sub>

<br>

<picture>
  <source media="(max-width: 600px)" srcset="assets/numeros-en-mobile.svg" />
  <img src="assets/numeros-en.svg" alt="Automated tests: 39 in Rota 304, 53 in BarberManager and 86 in Fantasy Basketball, all passing in CI." width="100%" />
</picture>


</div>

<br>

## Complete systems

Projects with a database, business rules, tests and deployment, built end to end.

### Rota 304 · Table management system

<a href="https://zaionluz.github.io/Portifolio/demos/rota304/index.html"><img src="assets/rota304-demo.webp" alt="Rota 304 in use: waiter PIN login, table map, order with a note, kitchen screen and bill closing with PIX" width="100%" /></a>

Tables and orders built for a restaurant: the waiter places orders from the phone with a PIN, kitchen and bar receive them instantly and the cashier closes the bill with splitting and PIX.

`16 tables` · `72 API routes` · `39 tests`

![React](https://img.shields.io/badge/-React-411630?style=flat-square&logo=react&logoColor=E3C4F5) ![Node.js](https://img.shields.io/badge/-Node.js-411630?style=flat-square&logo=nodedotjs&logoColor=E3C4F5) ![TypeScript](https://img.shields.io/badge/-TypeScript-411630?style=flat-square&logo=typescript&logoColor=E3C4F5)

**[Try it in the browser ↗](https://zaionluz.github.io/Portifolio/demos/rota304/index.html)** · [Code](https://github.com/ZaionLuz/Rota304-Sistema)

<br>

### BarberManager · Booking for barbershops

<a href="https://github.com/ZaionLuz/barbermanager-web"><img src="assets/barbermanager-demo.webp" alt="BarberManager live: the customer picks service, barber, day and time on the phone; the dashboard shows the day schedule and the revenue report" width="100%" /></a>

A SaaS where each barbershop gets its own address and customers book from their phone without an account. Dashboard with schedule, clients, reports and a Mercado Pago subscription.

`6 tables` · `36 routes` · `53 tests`

[![Testes](https://github.com/ZaionLuz/barbermanager-web/actions/workflows/testes.yml/badge.svg)](https://github.com/ZaionLuz/barbermanager-web/actions/workflows/testes.yml)

![Python](https://img.shields.io/badge/-Python-411630?style=flat-square&logo=python&logoColor=E3C4F5) ![Django](https://img.shields.io/badge/-Django-411630?style=flat-square&logo=django&logoColor=E3C4F5) ![PostgreSQL](https://img.shields.io/badge/-PostgreSQL-411630?style=flat-square&logo=postgresql&logoColor=E3C4F5)

**[See it live ↗](https://barbermanager-yk8b.onrender.com/entrar/)** · [Code](https://github.com/ZaionLuz/barbermanager-web)<br>
<sub>Test login: `barber@gmail.com` · `barber123`. Free hosting: the first visit may take up to a minute.</sub>

## Featured project

<a href="https://github.com/ZaionLuz/ProjetoCartolaNBA">
  <img src="assets/fantasy-demo.webp" alt="Fantasy Basketball running: picking players on the court, captain, a simulated round with 197 points and the ranking" width="100%" />
</a>

### Fantasy Basketball — Basketball Simulator Pro

A **fantasy basketball game** powered by a play-by-play match simulator calibrated against real NBA averages. You build a team with C$ 100, pick starters and a captain, games are simulated and every player scores for what they did on the court. Prices rise and fall, and you can compete in private leagues with friends and a global ranking.

- **Installable mobile app (PWA)** with offline mode and push notifications.
- **Desktop app (PySide6)** with an animated live game, stats, seasons and playoffs.
- **FastAPI backend** with SQLite/PostgreSQL, secure login, password recovery, Docker and **86 automated tests** on GitHub Actions.

![Python](https://img.shields.io/badge/-Python-411630?style=flat-square&logo=python&logoColor=E3C4F5) ![FastAPI](https://img.shields.io/badge/-FastAPI-411630?style=flat-square&logo=fastapi&logoColor=E3C4F5) ![Qt](https://img.shields.io/badge/-PySide6-411630?style=flat-square&logo=qt&logoColor=E3C4F5) ![JavaScript](https://img.shields.io/badge/-JavaScript-411630?style=flat-square&logo=javascript&logoColor=E3C4F5) ![Docker](https://img.shields.io/badge/-Docker-411630?style=flat-square&logo=docker&logoColor=E3C4F5)

**[Try the demo ↗](https://fantasy-basquete.onrender.com/app/)** · [View the project on GitHub](https://github.com/ZaionLuz/ProjetoCartolaNBA)<br>
<sub>The demo runs on a free host: the first visit can take up to 40 seconds.</sub>

### Other ways to create

**Corte & Navalha** — a conceptual barbershop landing page with light and dark themes. Contact is simulated, no data is collected. The demo is in Portuguese.  
[Try the page ↗](https://zaionluz.github.io/Landing_Demo/) · [GitHub](https://github.com/ZaionLuz/Landing_Demo)

**Dr. Maria Marta Andrade** — a dental practice website bringing together treatments, location and appointment contact.  
[Visit the website ↗](https://consultorio-odontologico-marta-andrade.pages.dev/)

**Helly Viagens** — a transport service visual identity featuring a circular emblem and a black and gold composition.  
[View the identity in my portfolio ↗](https://zaionluz.github.io/Portifolio/?lang=en#projects)

## Code beyond the screen

Projects focused on logic, structure and architecture:

- **[BarberManager Desktop](https://github.com/ZaionLuz/BarberManager)**: desktop version in Java 21 + JavaFX, controller, service and DAO layers, MySQL persistence.<br>
  ![Java](https://img.shields.io/badge/-Java-411630?style=flat-square&logo=openjdk&logoColor=E3C4F5) ![MySQL](https://img.shields.io/badge/-MySQL-411630?style=flat-square&logo=mysql&logoColor=E3C4F5)
- **[Calc-Num](https://github.com/ZaionLuz/Calc-Num)**: numerical methods: Bisection, Newton-Raphson, LU, Cholesky and Gauss-Jacobi.<br>
  ![Python](https://img.shields.io/badge/-Python-411630?style=flat-square&logo=python&logoColor=E3C4F5)

<img src="assets/divisor.svg" alt="" width="100%" />

### Learning alongside the work

My education continues as I build. I'm studying **Python and Java**, with an interest in backend development, databases and automation.

<picture>
  <source media="(max-width: 600px)" srcset="assets/stack-en-mobile.svg" />
  <img src="assets/stack-en.svg" alt="Technologies I use. Backend and data: Python, Django, FastAPI, Node.js, Java, PostgreSQL and MySQL. Front-end: React, TypeScript, JavaScript, HTML and CSS. Tools: Git, GitHub Actions, Docker and Playwright." width="100%" />
</picture>

### What I'm working on

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/ZaionLuz/ZaionLuz/output/atividade-en-mobile-dark.svg" />
  <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/ZaionLuz/ZaionLuz/output/atividade-en-mobile.svg" />
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/ZaionLuz/ZaionLuz/output/atividade-en-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/ZaionLuz/ZaionLuz/output/atividade-en.svg" />
  <img alt="Terminal showing git log with my most recent public commits across different projects, with repository, message and how long ago." src="https://raw.githubusercontent.com/ZaionLuz/ZaionLuz/output/atividade-en.svg" width="100%" />
</picture>

<br>

<div align="center">

### Want to talk about an internship?

If you have an opening in software development, or just want to chat about my projects, get in touch.

**[Message me on LinkedIn](https://www.linkedin.com/in/zaion-araujo)** · **[Contact me on WhatsApp](https://wa.me/5588997173005)**<br>
[Zaion0301@gmail.com](mailto:Zaion0301@gmail.com)

<sub>Zaion · Development & Design · Remote · Brazil</sub>

</div>

</details>
