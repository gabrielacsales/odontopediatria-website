# Dra. Marta Dantas | Odontopediatria

> Site profissional de odontopediatria, desenvolvido para aproximar famílias do cuidado odontológico e facilitar o contato com a Dra. Marta Cristina Dantas dos Santos.

![HTML5](https://img.shields.io/badge/HTML5-E34F26?logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?logo=javascript&logoColor=black)
![Vercel](https://img.shields.io/badge/Vercel-000000?logo=vercel&logoColor=white)

## Sobre o projeto

Website institucional responsivo, com identidade visual acolhedora, apresentação dos atendimentos, informações educativas e canais de contato para agendamento. O projeto combina uma experiência visual interativa com uma arquitetura estática, sem depender de um servidor de aplicação ou banco de dados.

## Funcionalidades

- Apresentação da profissional, formação e experiência clínica.
- Informações sobre atendimento infantil, prevenção e demais serviços odontológicos.
- Jornada de atendimento e seção de dúvidas frequentes.
- Animações e sequência visual educativa sobre dentição infantil.
- Navegação adaptada a computadores, tablets e celulares.
- Integração com WhatsApp para solicitar agendamento e contato profissional.
- Currículo profissional em PDF.
- Metadados SEO, Open Graph e dados estruturados Schema.org.
- Suporte à preferência por movimento reduzido e navegação acessível.

## Tecnologias

| Tecnologia | Finalidade |
| --- | --- |
| HTML5 | Estrutura semântica e conteúdo |
| CSS3 | Estilos, responsividade e identidade visual |
| JavaScript | Interações, animações e links de contato |
| Python 3 | Preparação dos arquivos estáticos |
| Vercel | Hospedagem e publicação |

## Estrutura do repositório

```text
odontopediatria-website/
├── index.html
├── assets.zip
├── build.py
├── vercel.json
├── Curriculo_Marta_Dantas_Odontopediatria_Paletav2.pdf
├── LEIA-ME.txt
└── README.md
```

O arquivo `assets.zip` contém os estilos, scripts, fontes, imagens e quadros das animações. Durante o build, esses arquivos são extraídos para `dist/assets/`; o HTML e o currículo são copiados para a pasta `dist/`.

## Executar localmente

Pré-requisitos: Git e Python 3.

```bash
git clone https://github.com/gabrielacsales/odontopediatria-website.git
cd odontopediatria-website
python3 build.py
python3 -m http.server 8000 --directory dist
```

Abra [http://localhost:8000](http://localhost:8000) no navegador. No Windows, caso necessário, substitua `python3` por `python`.

## Publicação na Vercel

O projeto contém configuração para hospedagem estática na Vercel.

| Configuração | Valor |
| --- | --- |
| Branch de produção | `main` |
| Application Preset | Other |
| Root Directory | `./` |
| Build Command | `python3 build.py` |
| Output Directory | `dist` |
| Variáveis de ambiente | Não necessárias |

Use um plano compatível com a finalidade profissional do website.

## Manutenção

- Conteúdo, formação e serviços: `index.html`.
- Contato: mantenha o número no HTML e na configuração de preparação do JavaScript em `build.py` sincronizados.
- Imagens, estilos e scripts: `assets.zip`.
- Currículo: arquivo PDF na raiz do projeto; mantenha seus links no HTML atualizados.

## Créditos

Desenvolvimento: [Gabriela Sales](https://github.com/gabrielacsales).

Conteúdo profissional: Dra. Marta Cristina Dantas dos Santos.

---
Material institucional destinado à apresentação profissional. A disponibilidade pública do repositório não implica autorização para reutilizar imagens, identidade visual ou conteúdo de terceiros.
