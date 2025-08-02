<p align="center">
  <img width="180px" src="docs/argos-logo-white.png"/>
</p>
<p align="center">
  A Web Platform for Secure Video Distribution with Embedded Watermarking
</p>

<p align="center">
  <a href="https://www.python.org">
    <img alt="Python 3.9.7" src="https://img.shields.io/badge/Python-3.9.7-3776AB.svg?style=flat&logo=python&logoColor=white" />
  </a>
  <a href="LICENSE">
    <img alt="MIT License" src="https://img.shields.io/badge/License-MIT-yellow.svg" />
  </a>
  <br /><br />
  <img src="https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white"/>
  <img src="https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white"/>
  <img src="https://img.shields.io/badge/CMUA%20Watermarking-Adversarial%20AI%20Defense-blueviolet?style=for-the-badge"/>
</p>

<p align="center">
  <a href="#english">English</a> ·
  <a href="#versão-em-português">Português</a>
</p>

---

### What is Argos?

**Argos** is an open-source web application that enables secure video sharing with embedded digital watermarks. It’s designed for organizations needing to trace access and prevent misuse of sensitive video content. This project was developed as a **Final Project (TCC)** at the **Escola Politécnica da Universidade de São Paulo**.

The platform supports:

* Watermarking each video with an encrypted user-specific identifier.
* Defending against DeepFake manipulation using CMUA (adversarial noise).
* Operating fully offline in local networks.

<p align="center">
  <img src="docs/overview-diagram_en_us.png"/>
</p>

📚 See the full documentation:

* 📄 [Final Thesis (PT-BR)](docs/Monografia%20Final%20-%20Argos.pdf)
* 📊 [Final Presentation (PT-BR)](docs/Apresentacao%20Final%20-%20Argos.pdf)

---

### Key Features

- 🧬 Dual watermarking: user tracking + AI attack prevention  
- 🧩 API-first architecture using Django Ninja  
- 🖥️ Simple and responsive frontend built with Franken UI  
- 🔒 Operates entirely on local networks for enhanced security  
- 🗄️ Lightweight data management with SQLite  

---

### Installation

> ⚠️ **Warning:** The steps below are written for **Windows**.  
> **Linux** and **macOS** users can follow the same steps with minimal changes to terminal commands.

> ⚠️ **Warning:** This project requires Python 3.9.7.

Follow the steps below to run Argos locally:

1. Clone the repository
```bash
git clone https://github.com/CezarGab/argos.git
cd argos
```

2. Create and activate virtual environment
```bash
python -m virtualenv venv
cd ./venv/Scripts
activate.bat  # or source ../bin/activate on Linux/macOS
cd ../..
```

3. Install dependencies
```bash
pip install -r requirements.txt
pip install -r requirements-offmark.txt
```

4. Clone Offmark library
```bash
cd ..
git clone https://github.com/CezarGab/offmark-py
cd argos
```

5. Run the server
```bash
python manage.py runserver
```

Finally, open `http://localhost:8000` in your browser to see the client side application.

---

### Example Credentials

| Username | Password     | Superuser? |
|----------|--------------|------------|
| admin    | admin        | ✅         |
| zuffo    | senhapsi3592 | ❌         |
| roseli   | senhapsi3592 | ❌         |

---

### API Access

All core features are exposed via REST endpoints. Interactive docs available at:

    http://localhost:8000/api/docs

---

### Django Admin

As a superuser, you can manage users and permissions at:

    http://localhost:8000/admin

---

### Database

All the data is stored in a local SQLite database. You can inspect it with [Beekeeper Studio](https://www.beekeeperstudio.io/).

---

## Acknowledgments

We thank the open-source projects that made Argos possible:

* **Franken UI**: A powerful open-source library of UI components that significantly enhanced Argos's user interface. [https://github.com/franken-ui/ui](https://github.com/franken-ui/ui)
* **Offmark**: This forensic digital watermarking framework was crucial for implementing our video content protection mechanisms. [https://github.com/eluv-io/offmark-py](https://github.com/eluv-io/offmark-py)
* **Django**: The robust and versatile web framework that served as the backbone for Argos's backend development. [https://www.djangoproject.com/](https://www.djangoproject.com/)
* **Django Ninja**: An excellent and efficient tool that streamlined our API development within the Django ecosystem. [https://django-ninja.dev](https://django-ninja.dev)
* **SQLite**: The reliable and lightweight embedded database system that provided essential data storage for the project. [https://www.sqlite.org/](https://www.sqlite.org/)

---

### Support the Project

Ways to support or improve the project:

* __Starring__: If you find the app useful, consider starring the repository.
* __Reporting Issues__: If you find a bug or have a suggestion for a new feature, please report it via the [Issue tab](https://github.com/CezarGab/argos/issues).
* __Contributing Code__: If there is an open issue that you think you can help with, submit a pull request.

---

### License

Released under the [MIT License](LICENSE).

---

## Versão em português

### O que é Argos?

**Argos** é uma aplicação web de código aberto que possibilita o compartilhamento seguro de vídeos com marcas d'água forenses. Foi projetada para organizações que precisam rastrear acessos e prevenir o uso indevido de conteúdo de vídeo sensível. Este projeto foi desenvolvido como **Trabalho de Conclusão de Curso (TCC)** na **Escola Politécnica da Universidade de São Paulo**, orientado pelo Prof. Dr. Marcio Lobo.

A plataforma oferece:

* Marca d'água em cada vídeo com um identificador criptografado específico do usuário.
* Defesa contra manipulação por DeepFake usando CMUA (ruído adversarial).
* Operação totalmente offline em redes locais.

<p align="center">
  <img src="docs/overview-diagram_pt_br.png"/>
</p>

📚 Documentação completa:

* 📄 [Monografia Final (PT-BR)](docs/Monografia%20Final%20-%20Argos.pdf)
* 📊 [Apresentação Final (PT-BR)](docs/Apresentacao%20Final%20-%20Argos.pdf)

---

### Funcionalidades

- 🔐 Proteção dupla por marca d’água
- 🌐 API em Django Ninja
- 🖥️ Frontend simplificado com Franken UI
- 🗃️ Banco de dados local com SQLite
- 🧠 Defesa contra DeepFake com ruído adversarial

---

### Instalação

> ⚠️ **Atenção:** Os passos abaixo foram escritos para **Windows**.  
> Usuários de **Linux** ou **macOS** podem seguir os mesmos passos com adaptações mínimas nos comandos do terminal.

> ⚠️ **Warning:** Este projeto requer Python 3.9.7.

Siga os passos abaixo para rodar localmente:

1. Clone o repositório
```bash
git clone https://github.com/CezarGab/argos.git
cd argos
```

2. Crie e ative o ambiente virtual
```bash
python -m virtualenv venv
cd ./venv/Scripts
activate.bat  # ou source ../bin/activate no Linux/macOS
cd ../..
```

3. Instale as dependências
```bash
pip install -r requirements.txt
pip install -r requirements-offmark.txt
```

4. Clone o repositório offmark
```bash
cd ..
git clone https://github.com/CezarGab/offmark-py
cd argos
```

5. Execute o servidor
```bash
python manage.py runserver
```

Abra `http://localhost:8000` no navegador.

---

### Credenciais de exemplo

| Usuário | Senha       | Admin?     |
|---------|-------------|------------|
| admin   | admin       | ✅         |
| zuffo   | senhapsi3592| ❌         |
| roseli  | senhapsi3592| ❌        |

---

### Acesso à API

Acesse a interface interativa (swagger) da API em:

    http://localhost:8000/api/docs

---

### Admin Django

Com uma conta superuser, gerencie usuários e permissões em:

    http://localhost:8000/admin

---

### Banco de Dados

Os dados são armazenados em SQLite. Recomendamos o uso do [Beekeeper Studio](https://www.beekeeperstudio.io/) para gerenciamento.

---

### Licença

Distribuído sob a [Licença MIT](LICENSE).