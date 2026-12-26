<a href="https://zaionluz.github.io/Portifolio/">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/zaion-banner-mobile.svg" />
    <img src="assets/zaion-banner.svg" alt="Zaion, Dev e Design. Um terminal roda os testes de três sistemas: 39 passando no Rota 304, 53 no BarberManager e 86 no Fantasy Basquete." width="100%" />
  </picture>
</a>

<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/faixa-dia.svg" />
  <img src="assets/faixa-noite.svg" alt="Projetos: Alfabeto em Libras, LeitorLabial, Fantasy Basquete, Palheta Solar, Rota 304 e BarberManager" width="100%" />
</picture>

<details open>
<summary><b>Português</b></summary>

<br>

<div align="center">

### Em busca do primeiro estágio em desenvolvimento de software.

Sou **Zaion Araújo**, estudante de **Ciência da Computação no IFCE** (6º período).<br>
Construo sistemas completos, com banco de dados, testes e deploy, em Python, Java e web. Trabalho de forma 100% remota e busco estágio em desenvolvimento.

<img src="assets/disponivel.svg" alt="Aberto a estágio, trabalho remoto" height="32" />

**[Conheça meu trabalho ↗](https://zaionluz.github.io/Portifolio/)**

[![Portfólio](https://img.shields.io/badge/Portf%C3%B3lio-341127?style=for-the-badge&logo=githubpages&logoColor=FFF0E4)](https://zaionluz.github.io/Portifolio/)
[![WhatsApp](https://img.shields.io/badge/WhatsApp-C4400C?style=for-the-badge&logo=whatsapp&logoColor=FFF0E4)](https://wa.me/5588997173005)
[![Gmail](https://img.shields.io/badge/Gmail-B8265C?style=for-the-badge&logo=gmail&logoColor=FFF0E4)](mailto:Zaion0301@gmail.com)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-7A1F6B?style=for-the-badge&logo=linkedin&logoColor=FFF0E4)](https://www.linkedin.com/in/zaion-araujo)

<sub>🧭 [Destaques](#projetos-em-destaque) · [Sistemas](#sistemas-completos) · [LeitorLabial](#leitorlabial) · [Palheta Solar](#palheta-solar) · [Outros](#outras-formas-de-criar) · [Código](#código-além-da-tela) · [Stack](#o-que-estou-construindo-junto-com-os-projetos) · [Contato](#vamos-conversar-sobre-uma-vaga-de-estágio)</sub>

<br>

<picture>
  <source media="(max-width: 600px)" srcset="assets/numeros-mobile.svg" />
  <img src="assets/numeros.svg" alt="Testes automatizados: 39 no Rota 304, 53 no BarberManager e 86 no Fantasy Basquete, todos passando." width="100%" />
</picture>


</div>

<br>

## Projetos em destaque

### Alfabeto manual de Libras

<a href="https://zaionluz.github.io/TradutordeLibras/"><img src="assets/libras-demo.webp" alt="Site do alfabeto manual de Libras: no computador, seis mãos desenhadas soletram LIBRAS; no celular, o guia mostra como fazer cada letra" width="100%" /></a>

A webcam lê a mão, o site reconhece as letras do **alfabeto manual de Libras** e **28 sinais** isolados, monta o texto e fala. Treinei as redes neurais em PyTorch sobre os pontos das mãos e as levei para o navegador: a imagem da câmera não é enviada a ninguém.

`27 letras` · `28 sinais` · `409 testes`

![React](https://img.shields.io/badge/-React-341127?style=flat-square&logo=react&logoColor=FFF0E4) ![TypeScript](https://img.shields.io/badge/-TypeScript-341127?style=flat-square&logo=typescript&logoColor=FFF0E4) ![Python](https://img.shields.io/badge/-Python-341127?style=flat-square&logo=python&logoColor=FFF0E4) ![PyTorch](https://img.shields.io/badge/-PyTorch-341127?style=flat-square&logo=pytorch&logoColor=FFF0E4) ![ONNX](https://img.shields.io/badge/-ONNX-341127?style=flat-square&logo=onnx&logoColor=FFF0E4)

**[Abrir o site ↗](https://zaionluz.github.io/TradutordeLibras/)** · [Código](https://github.com/ZaionLuz/TradutordeLibras)<br>
<sub>Precisa de webcam. A rede neural lê 13 letras, e as outras 14 seguem regras, ainda sem teste com várias pessoas. Os sinais foram medidos em gravações, não com a webcam.</sub>

### LeitorLabial

<a href="https://zaionluz.github.io/LeitorLabial/"><img src="assets/leitorlabial-demo.webp" alt="Site do LeitorLabial: a frase Fale sem voz e uma boca desenhada com os pontos que a câmera acompanha" width="100%" /></a>

Para quem perdeu a voz mas ainda articula as palavras. A webcam acompanha **40 pontos dos lábios** no navegador aprende cinco palavras com a própria pessoa e lê essas palavras sem som.

![React](https://img.shields.io/badge/-React-341127?style=flat-square&logo=react&logoColor=FFF0E4) ![TypeScript](https://img.shields.io/badge/-TypeScript-341127?style=flat-square&logo=typescript&logoColor=FFF0E4) ![Python](https://img.shields.io/badge/-Python-341127?style=flat-square&logo=python&logoColor=FFF0E4) ![PyTorch](https://img.shields.io/badge/-PyTorch-341127?style=flat-square&logo=pytorch&logoColor=FFF0E4)

**[Abrir o site ↗](https://zaionluz.github.io/LeitorLabial/)** · [Código](https://github.com/ZaionLuz/LeitorLabial)<br>
<sub>Precisa de webcam. A imagem é analisada no próprio aparelho.</sub>

<a href="https://github.com/ZaionLuz/ProjetoCartolaNBA">
  <img src="assets/fantasy-demo.webp" alt="Fantasy Basquete rodando: escalação dos jogadores na quadra, capitão, rodada simulada com 197 pontos e ranking" width="100%" />
</a>

### Fantasy Basquete — Basketball Simulator Pro

Um **fantasy de basquete no estilo Cartola** com um simulador de partidas jogada a jogada calibrado com médias reais da NBA. Você monta o time com C$ 100, escala titulares e capitão, os jogos são simulados e cada jogador pontua pelo que fez em quadra. Tem mercado que valoriza e desvaloriza, ligas privadas entre amigos e ranking.

- **App mobile (PWA)** instalável, com modo offline e notificações push.
- **App desktop (PySide6)** com jogo ao vivo animado, estatísticas, temporada e playoffs.
- **Backend FastAPI** com SQLite/PostgreSQL, login seguro, recuperação de senha, Docker e **86 testes automatizados** no GitHub Actions.

![Python](https://img.shields.io/badge/-Python-341127?style=flat-square&logo=python&logoColor=FFF0E4) ![FastAPI](https://img.shields.io/badge/-FastAPI-341127?style=flat-square&logo=fastapi&logoColor=FFF0E4) ![Qt](https://img.shields.io/badge/-PySide6-341127?style=flat-square&logo=qt&logoColor=FFF0E4) ![JavaScript](https://img.shields.io/badge/-JavaScript-341127?style=flat-square&logo=javascript&logoColor=FFF0E4) ![Docker](https://img.shields.io/badge/-Docker-341127?style=flat-square&logo=docker&logoColor=FFF0E4)

**[Testar a demo ↗](https://fantasy-basquete.onrender.com/app/)** · [Ver o projeto no GitHub](https://github.com/ZaionLuz/ProjetoCartolaNBA)<br>
<sub>A demo fica numa hospedagem gratuita: a primeira abertura pode levar até 40 segundos.</sub>

## Sistemas completos

Projetos com banco de dados, regras de negócio, testes e deploy, feitos de ponta a ponta.

### Rota 304 · Sistema de Mesas

<a href="https://zaionluz.github.io/Portifolio/demos/rota304/index.html"><img src="assets/rota304-demo.webp" alt="Rota 304 em uso: login do garçom com PIN, mapa de mesas, pedido com observação, tela da cozinha e fechamento da conta com PIX" width="100%" /></a>

Mesas e comandas feitas para um restaurante: o garçom lança o pedido pelo celular com PIN, cozinha e bar recebem na hora e o caixa fecha a conta com divisão e PIX.

`16 tabelas` · `72 rotas de API` · `39 testes`

![React](https://img.shields.io/badge/-React-341127?style=flat-square&logo=react&logoColor=FFF0E4) ![Node.js](https://img.shields.io/badge/-Node.js-341127?style=flat-square&logo=nodedotjs&logoColor=FFF0E4) ![TypeScript](https://img.shields.io/badge/-TypeScript-341127?style=flat-square&logo=typescript&logoColor=FFF0E4)

**[Testar no navegador ↗](https://zaionluz.github.io/Portifolio/demos/rota304/index.html)** · [Código](https://github.com/ZaionLuz/Rota304-Sistema)

<br>

### BarberManager · Agenda para Barbearias

<a href="https://github.com/ZaionLuz/barbermanager-web"><img src="assets/barbermanager-demo.webp" alt="BarberManager no ar: o cliente escolhe serviço, barbeiro, dia e horário pelo celular; o painel mostra a agenda do dia e o relatório de faturamento" width="100%" /></a>

SaaS em que cada barbearia tem um endereço próprio e o cliente agenda pelo celular, sem criar conta. Painel com agenda, clientes, relatórios e assinatura pelo Mercado Pago.

`6 tabelas` · `36 rotas` · `53 testes`

[![Testes](https://github.com/ZaionLuz/barbermanager-web/actions/workflows/testes.yml/badge.svg)](https://github.com/ZaionLuz/barbermanager-web/actions/workflows/testes.yml)

![Python](https://img.shields.io/badge/-Python-341127?style=flat-square&logo=python&logoColor=FFF0E4) ![Django](https://img.shields.io/badge/-Django-341127?style=flat-square&logo=django&logoColor=FFF0E4) ![PostgreSQL](https://img.shields.io/badge/-PostgreSQL-341127?style=flat-square&logo=postgresql&logoColor=FFF0E4)

**[Ver no ar ↗](https://barbermanager-yk8b.onrender.com/entrar/)** · [Código](https://github.com/ZaionLuz/barbermanager-web)<br>
<sub>Login de teste: `barber@gmail.com` · `barber123`. Hospedagem gratuita: a primeira abertura pode levar até 1 minuto.</sub>

### Palheta Solar

<a href="https://zaionluz.github.io/MeuGH3/"><img src="assets/palheta-solar-demo.webp" alt="Palheta Solar, jogo de ritmo: botões redondos coloridos descem até o alvo diante de um pôr do sol, e um neon de pôr do sol toma a tela quando o especial é ativado" width="100%" /></a>

Jogo de ritmo que nasceu na página 404 do portfólio e ganhou casa própria: cinco botões, palhetada, notas longas com distorção e um especial que dobra os pontos. Traz cinco músicas de licença livre, toca as suas sem enviar nada e funciona sem internet. Canvas e Web Audio, sem biblioteca.

`5 botões` · `5 músicas livres`

![JavaScript](https://img.shields.io/badge/-JavaScript-341127?style=flat-square&logo=javascript&logoColor=FFF0E4) ![CSS](https://img.shields.io/badge/-CSS-341127?style=flat-square&logo=css&logoColor=FFF0E4)

**[Jogar ↗](https://zaionluz.github.io/MeuGH3/)** · [Código](https://github.com/ZaionLuz/MeuGH3) · [Créditos das músicas](https://github.com/ZaionLuz/MeuGH3/blob/main/CREDITOS.md)

### Outras formas de criar

<p align="center">
  <a href="https://consultorio-odontologico-marta-andrade.pages.dev/"><img src="assets/marta-demo.webp" alt="Site da Dra. Maria Marta Andrade: abertura em vinho com a logo em medalhão, tratamentos com desenhos que se traçam na tela e o endereço do consultório" width="410" /></a>
  <a href="https://zaionluz.github.io/Landing_Demo/"><img src="assets/corte-navalha-demo.webp" alt="Corte &amp; Navalha: poste de barbearia girando, troca do tema escuro para o claro, menu de serviços, barbeiros e uma reserva simulada que preenche a comanda" width="410" /></a>
</p>

**Dra. Maria Marta Andrade** — site de uma cirurgiã-dentista de Aracati (CE), cliente real. As fitas e o dourado da logo viraram o visual da página, e cada tratamento tem um desenho em linha que se traça na tela.

![React](https://img.shields.io/badge/-React-341127?style=flat-square&logo=react&logoColor=FFF0E4) ![TypeScript](https://img.shields.io/badge/-TypeScript-341127?style=flat-square&logo=typescript&logoColor=FFF0E4) ![Vite](https://img.shields.io/badge/-Vite-341127?style=flat-square&logo=vite&logoColor=FFF0E4)

**[Visitar o site ↗](https://consultorio-odontologico-marta-andrade.pages.dev/)** · [Código](https://github.com/ZaionLuz/landing-marta-andrade)

**Corte & Navalha** — landing page de uma barbearia fictícia, com as cores do poste de barbeiro e temas claro e escuro. A reserva preenche uma comanda na hora e é simulada: nenhum dado é enviado. São 19 testes no navegador a cada push.

![HTML](https://img.shields.io/badge/-HTML-341127?style=flat-square&logo=html5&logoColor=FFF0E4) ![CSS](https://img.shields.io/badge/-CSS-341127?style=flat-square&logo=css&logoColor=FFF0E4) ![JavaScript](https://img.shields.io/badge/-JavaScript-341127?style=flat-square&logo=javascript&logoColor=FFF0E4)

**[Experimentar a página ↗](https://zaionluz.github.io/Landing_Demo/)** · [Código](https://github.com/ZaionLuz/Landing_Demo)

**Helly Viagens** — identidade visual para um serviço de transporte, com emblema circular e composição em preto e dourado.  
[Ver a identidade no portfólio ↗](https://zaionluz.github.io/Portifolio/#projects)

## Código além da tela

Projetos em que o foco é lógica, estrutura e arquitetura:

- **[BarberManager Desktop](https://github.com/ZaionLuz/BarberManager)**: versão desktop em Java 21 + JavaFX, camadas controller, service e DAO, persistência em MySQL.<br>
  ![Java](https://img.shields.io/badge/-Java-341127?style=flat-square&logo=openjdk&logoColor=FFF0E4) ![MySQL](https://img.shields.io/badge/-MySQL-341127?style=flat-square&logo=mysql&logoColor=FFF0E4)
- **[Calc-Num](https://github.com/ZaionLuz/Calc-Num)**: métodos numéricos: Bisseção, Newton-Raphson, LU, Cholesky e Gauss-Jacobi.<br>
  ![Python](https://img.shields.io/badge/-Python-341127?style=flat-square&logo=python&logoColor=FFF0E4)

<img src="assets/divisor.svg" alt="" width="100%" />

### O que estou construindo junto com os projetos

Minha formação também acontece enquanto desenvolvo. Estou estudando **Python e Java** e aprofundando meu interesse em backend, bancos de dados e automação.

<picture>
  <source media="(max-width: 600px)" srcset="assets/stack-mobile.svg" />
  <img src="assets/stack.svg" alt="Tecnologias que uso. Backend e dados: Python, Django, FastAPI, Node.js, Java, PostgreSQL, MySQL e PyTorch. Front-end: React, TypeScript, JavaScript, HTML e CSS. Ferramentas: Git, GitHub Actions, Docker e Playwright." width="100%" />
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

I'm **Zaion Araújo**, a **Computer Science student at IFCE** (6th semester).<br>
I build complete systems with databases, tests and deployment in Python, Java and the web. I work fully remote and I'm looking for a development internship.

<img src="assets/disponivel-en.svg" alt="Open to internships, remote work" height="32" />

**[Explore my work ↗](https://zaionluz.github.io/Portifolio/?lang=en)**

[![Portfolio](https://img.shields.io/badge/Portfolio-341127?style=for-the-badge&logo=githubpages&logoColor=FFF0E4)](https://zaionluz.github.io/Portifolio/?lang=en)
[![WhatsApp](https://img.shields.io/badge/WhatsApp-C4400C?style=for-the-badge&logo=whatsapp&logoColor=FFF0E4)](https://wa.me/5588997173005)
[![Gmail](https://img.shields.io/badge/Gmail-B8265C?style=for-the-badge&logo=gmail&logoColor=FFF0E4)](mailto:Zaion0301@gmail.com)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-7A1F6B?style=for-the-badge&logo=linkedin&logoColor=FFF0E4)](https://www.linkedin.com/in/zaion-araujo)

<sub>🧭 [Featured](#featured-projects) · [Systems](#complete-systems) · [LeitorLabial](#leitorlabial--lip-reading) · [Palheta Solar](#palheta-solar-1) · [Others](#other-ways-to-create) · [Code](#code-beyond-the-screen) · [Stack](#learning-alongside-the-work) · [Contact](#want-to-talk-about-an-internship)</sub>

<br>

<picture>
  <source media="(max-width: 600px)" srcset="assets/numeros-en-mobile.svg" />
  <img src="assets/numeros-en.svg" alt="Automated tests: 39 in Rota 304, 53 in BarberManager and 86 in Fantasy Basketball, all passing." width="100%" />
</picture>


</div>

<br>

## Featured projects

### Libras Fingerspelling

<a href="https://zaionluz.github.io/TradutordeLibras/"><img src="assets/libras-demo.webp" alt="Libras fingerspelling website: on desktop, six drawn hands spell LIBRAS; on the phone, the guide shows how to make each letter" width="100%" /></a>

The webcam reads the hand, the site recognizes the letters of the **Libras (Brazilian Sign Language) manual alphabet** and **28 isolated signs**, builds the text and speaks it. I trained the neural networks in PyTorch on hand points and took them to the browser: the camera image is never sent anywhere.

`27 letters` · `28 signs` · `409 tests`

![React](https://img.shields.io/badge/-React-341127?style=flat-square&logo=react&logoColor=FFF0E4) ![TypeScript](https://img.shields.io/badge/-TypeScript-341127?style=flat-square&logo=typescript&logoColor=FFF0E4) ![Python](https://img.shields.io/badge/-Python-341127?style=flat-square&logo=python&logoColor=FFF0E4) ![PyTorch](https://img.shields.io/badge/-PyTorch-341127?style=flat-square&logo=pytorch&logoColor=FFF0E4) ![ONNX](https://img.shields.io/badge/-ONNX-341127?style=flat-square&logo=onnx&logoColor=FFF0E4)

**[Open the site ↗](https://zaionluz.github.io/TradutordeLibras/)** · [Code](https://github.com/ZaionLuz/TradutordeLibras)<br>
<sub>Needs a webcam. The neural network reads 13 letters; the other 14 follow rules, not yet tested with several people. The signs were measured on recordings, not with the webcam. The site is in Portuguese.</sub>

### LeitorLabial · Lip reading

<a href="https://zaionluz.github.io/LeitorLabial/"><img src="assets/leitorlabial-demo.webp" alt="LeitorLabial website, in Portuguese: the words Fale sem voz and a drawn mouth with the points the camera tracks" width="100%" /></a>

For people who lost their voice but can still mouth words. The webcam tracks **40 points on the lips** in the browser learns five words from the person and reads them without sound.

![React](https://img.shields.io/badge/-React-341127?style=flat-square&logo=react&logoColor=FFF0E4) ![TypeScript](https://img.shields.io/badge/-TypeScript-341127?style=flat-square&logo=typescript&logoColor=FFF0E4) ![Python](https://img.shields.io/badge/-Python-341127?style=flat-square&logo=python&logoColor=FFF0E4) ![PyTorch](https://img.shields.io/badge/-PyTorch-341127?style=flat-square&logo=pytorch&logoColor=FFF0E4)

**[Open the site ↗](https://zaionluz.github.io/LeitorLabial/)** · [Code](https://github.com/ZaionLuz/LeitorLabial)<br>
<sub>Needs a webcam. The image is analyzed on your own device. The site is in Portuguese.</sub>

<a href="https://github.com/ZaionLuz/ProjetoCartolaNBA">
  <img src="assets/fantasy-demo.webp" alt="Fantasy Basketball running: picking players on the court, captain, a simulated round with 197 points and the ranking" width="100%" />
</a>

### Fantasy Basketball — Basketball Simulator Pro

A **fantasy basketball game** powered by a play-by-play match simulator calibrated against real NBA averages. You build a team with C$ 100, pick starters and a captain, games are simulated and every player scores for what they did on the court. Prices rise and fall, and you can compete in private leagues with friends and a global ranking.

- **Installable mobile app (PWA)** with offline mode and push notifications.
- **Desktop app (PySide6)** with an animated live game, stats, seasons and playoffs.
- **FastAPI backend** with SQLite/PostgreSQL, secure login, password recovery, Docker and **86 automated tests** on GitHub Actions.

![Python](https://img.shields.io/badge/-Python-341127?style=flat-square&logo=python&logoColor=FFF0E4) ![FastAPI](https://img.shields.io/badge/-FastAPI-341127?style=flat-square&logo=fastapi&logoColor=FFF0E4) ![Qt](https://img.shields.io/badge/-PySide6-341127?style=flat-square&logo=qt&logoColor=FFF0E4) ![JavaScript](https://img.shields.io/badge/-JavaScript-341127?style=flat-square&logo=javascript&logoColor=FFF0E4) ![Docker](https://img.shields.io/badge/-Docker-341127?style=flat-square&logo=docker&logoColor=FFF0E4)

**[Try the demo ↗](https://fantasy-basquete.onrender.com/app/)** · [View the project on GitHub](https://github.com/ZaionLuz/ProjetoCartolaNBA)<br>
<sub>The demo runs on a free host: the first visit can take up to 40 seconds.</sub>

## Complete systems

Projects with a database, business rules, tests and deployment, built end to end.

### Rota 304 · Table management system

<a href="https://zaionluz.github.io/Portifolio/demos/rota304/index.html"><img src="assets/rota304-demo.webp" alt="Rota 304 in use: waiter PIN login, table map, order with a note, kitchen screen and bill closing with PIX" width="100%" /></a>

Tables and orders built for a restaurant: the waiter places orders from the phone with a PIN, kitchen and bar receive them instantly and the cashier closes the bill with splitting and PIX.

`16 tables` · `72 API routes` · `39 tests`

![React](https://img.shields.io/badge/-React-341127?style=flat-square&logo=react&logoColor=FFF0E4) ![Node.js](https://img.shields.io/badge/-Node.js-341127?style=flat-square&logo=nodedotjs&logoColor=FFF0E4) ![TypeScript](https://img.shields.io/badge/-TypeScript-341127?style=flat-square&logo=typescript&logoColor=FFF0E4)

**[Try it in the browser ↗](https://zaionluz.github.io/Portifolio/demos/rota304/index.html)** · [Code](https://github.com/ZaionLuz/Rota304-Sistema)

<br>

### BarberManager · Booking for barbershops

<a href="https://github.com/ZaionLuz/barbermanager-web"><img src="assets/barbermanager-demo.webp" alt="BarberManager live: the customer picks service, barber, day and time on the phone; the dashboard shows the day schedule and the revenue report" width="100%" /></a>

A SaaS where each barbershop gets its own address and customers book from their phone without an account. Dashboard with schedule, clients, reports and a Mercado Pago subscription.

`6 tables` · `36 routes` · `53 tests`

[![Testes](https://github.com/ZaionLuz/barbermanager-web/actions/workflows/testes.yml/badge.svg)](https://github.com/ZaionLuz/barbermanager-web/actions/workflows/testes.yml)

![Python](https://img.shields.io/badge/-Python-341127?style=flat-square&logo=python&logoColor=FFF0E4) ![Django](https://img.shields.io/badge/-Django-341127?style=flat-square&logo=django&logoColor=FFF0E4) ![PostgreSQL](https://img.shields.io/badge/-PostgreSQL-341127?style=flat-square&logo=postgresql&logoColor=FFF0E4)

**[See it live ↗](https://barbermanager-yk8b.onrender.com/entrar/)** · [Code](https://github.com/ZaionLuz/barbermanager-web)<br>
<sub>Test login: `barber@gmail.com` · `barber123`. Free hosting: the first visit may take up to a minute.</sub>

### Palheta Solar

<a href="https://zaionluz.github.io/MeuGH3/"><img src="assets/palheta-solar-demo.webp" alt="Palheta Solar, a rhythm game: round coloured buttons fall towards the targets in front of a sunset, and a neon sunset takes over the screen when the special is on" width="100%" /></a>

A rhythm game that started on the portfolio’s 404 page and got a home of its own: five buttons, strumming, long notes with a pitch wobble and a special that doubles the points. It comes with five freely licensed songs, plays yours without uploading anything and works offline. Canvas and Web Audio, no library.

`5 buttons` · `5 free songs`

![JavaScript](https://img.shields.io/badge/-JavaScript-341127?style=flat-square&logo=javascript&logoColor=FFF0E4) ![CSS](https://img.shields.io/badge/-CSS-341127?style=flat-square&logo=css&logoColor=FFF0E4)

**[Play ↗](https://zaionluz.github.io/MeuGH3/)** · [Code](https://github.com/ZaionLuz/MeuGH3) · [Music credits](https://github.com/ZaionLuz/MeuGH3/blob/main/CREDITOS.md)

### Other ways to create

<p align="center">
  <a href="https://consultorio-odontologico-marta-andrade.pages.dev/"><img src="assets/marta-demo.webp" alt="Dr. Maria Marta Andrade’s website: a wine-colored opening with the logo as a medallion, treatments with drawings that trace themselves and the practice address" width="410" /></a>
  <a href="https://zaionluz.github.io/Landing_Demo/"><img src="assets/corte-navalha-demo.webp" alt="Corte &amp; Navalha: a turning barber pole, the switch from dark to light theme, the service menu, the barbers and a simulated booking that fills in a ticket" width="410" /></a>
</p>

**Dr. Maria Marta Andrade** — website for a dentist in Aracati, Brazil, a real client. The ribbons and gold of the logo became the look of the page, and each treatment has a line drawing that traces itself on screen. The site is in Portuguese.

![React](https://img.shields.io/badge/-React-341127?style=flat-square&logo=react&logoColor=FFF0E4) ![TypeScript](https://img.shields.io/badge/-TypeScript-341127?style=flat-square&logo=typescript&logoColor=FFF0E4) ![Vite](https://img.shields.io/badge/-Vite-341127?style=flat-square&logo=vite&logoColor=FFF0E4)

**[Visit the website ↗](https://consultorio-odontologico-marta-andrade.pages.dev/)** · [Code](https://github.com/ZaionLuz/landing-marta-andrade)

**Corte & Navalha** — landing page for a fictional barbershop, with the colors of the barber pole and light and dark themes. The booking fills in a ticket as you choose and is simulated: no data is sent. 19 browser tests run on every push. The demo is in Portuguese.

![HTML](https://img.shields.io/badge/-HTML-341127?style=flat-square&logo=html5&logoColor=FFF0E4) ![CSS](https://img.shields.io/badge/-CSS-341127?style=flat-square&logo=css&logoColor=FFF0E4) ![JavaScript](https://img.shields.io/badge/-JavaScript-341127?style=flat-square&logo=javascript&logoColor=FFF0E4)

**[Try the page ↗](https://zaionluz.github.io/Landing_Demo/)** · [Code](https://github.com/ZaionLuz/Landing_Demo)

**Helly Viagens** — a transport service visual identity featuring a circular emblem and a black and gold composition.  
[View the identity in my portfolio ↗](https://zaionluz.github.io/Portifolio/?lang=en#projects)

## Code beyond the screen

Projects focused on logic, structure and architecture:

- **[BarberManager Desktop](https://github.com/ZaionLuz/BarberManager)**: desktop version in Java 21 + JavaFX, controller, service and DAO layers, MySQL persistence.<br>
  ![Java](https://img.shields.io/badge/-Java-341127?style=flat-square&logo=openjdk&logoColor=FFF0E4) ![MySQL](https://img.shields.io/badge/-MySQL-341127?style=flat-square&logo=mysql&logoColor=FFF0E4)
- **[Calc-Num](https://github.com/ZaionLuz/Calc-Num)**: numerical methods: Bisection, Newton-Raphson, LU, Cholesky and Gauss-Jacobi.<br>
  ![Python](https://img.shields.io/badge/-Python-341127?style=flat-square&logo=python&logoColor=FFF0E4)

<img src="assets/divisor.svg" alt="" width="100%" />

### Learning alongside the work

My education continues as I build. I'm studying **Python and Java**, with an interest in backend development, databases and automation.

<picture>
  <source media="(max-width: 600px)" srcset="assets/stack-en-mobile.svg" />
  <img src="assets/stack-en.svg" alt="Technologies I use. Backend and data: Python, Django, FastAPI, Node.js, Java, PostgreSQL, MySQL and PyTorch. Front-end: React, TypeScript, JavaScript, HTML and CSS. Tools: Git, GitHub Actions, Docker and Playwright." width="100%" />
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

<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/ceu-dia.svg" />
  <img src="assets/ceu-noite.svg" alt="Sol no horizonte: pôr do sol em neon no tema escuro e sol nascendo no tema claro" width="100%" />
</picture>
