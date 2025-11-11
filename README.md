# 💰 Controle de Gastos

Aplicativo web para controle de gastos pessoais, desenvolvido com Flask e otimizado para dispositivos móveis.

## 🚀 Funcionalidades

- **Autenticação de Usuários**: Cadastro e login seguro
- **Gestão de Rendas**: Adicione e gerencie suas fontes de renda
- **Gestão de Gastos**: Registre seus gastos por categoria
- **Dashboard**: Visualize resumo financeiro do mês atual
- **Gráficos e Estatísticas**: 
  - Gráfico de pizza com gastos por categoria
  - Gráfico de linha com evolução mensal de rendas e gastos
- **Design Responsivo**: Interface otimizada para celulares e tablets

## 📋 Pré-requisitos

- Python 3.11+
- pip (gerenciador de pacotes Python)

## 🛠️ Instalação Local

1. Clone ou baixe este repositório

2. Crie um ambiente virtual (recomendado):
```bash
python -m venv venv
```

3. Ative o ambiente virtual:
   - Windows:
   ```bash
   venv\Scripts\activate
   ```
   - Linux/Mac:
   ```bash
   source venv/bin/activate
   ```

4. Instale as dependências:
```bash
pip install -r requirements.txt
```

**Nota:** O `psycopg2-binary` está comentado no `requirements.txt` pois não é necessário para desenvolvimento local (usamos SQLite). Ele será necessário apenas quando fizer deploy no Heroku.

5. Execute a aplicação:
```bash
python app.py
```

6. Acesse no navegador: `http://localhost:5000`

## 🌐 Deploy em Plataformas Gratuitas

> 📖 **Guia Completo**: Veja o arquivo [DEPLOY.md](DEPLOY.md) para uma comparação detalhada das plataformas e dicas de otimização.

### Opções Disponíveis

Existem várias alternativas gratuitas ao Heroku para hospedar sua aplicação:

1. **Render** (Recomendado) - Plano gratuito com PostgreSQL incluído
2. **Railway** - Similar ao Heroku, muito fácil de usar
3. **Fly.io** - Boa performance, servidores globais
4. **PythonAnywhere** - Especializado em Python
5. **Heroku** - Ainda oferece plano gratuito limitado

### 🚀 Deploy no Render (Recomendado)

O Render oferece um plano gratuito generoso com PostgreSQL incluído:

1. **Crie uma conta no Render**: https://render.com

2. **Crie um novo Web Service**:
   - Clique em "New +" → "Web Service"
   - Conecte seu repositório Git (GitHub, GitLab, etc.)
   - Ou faça upload manual dos arquivos

3. **Configure o serviço**:
   - **Name**: nome-do-seu-app
   - **Environment**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`
   - **Plan**: Free

4. **Adicione PostgreSQL**:
   - Clique em "New +" → "PostgreSQL"
   - Escolha o plano "Free"
   - Copie a "Internal Database URL"

5. **Configure variáveis de ambiente**:
   - No seu Web Service, vá em "Environment"
   - Adicione:
     - `SECRET_KEY`: Gere uma chave (use: `python -c "import secrets; print(secrets.token_hex(32))"`)
     - `DATABASE_URL`: Cole a URL do PostgreSQL que você copiou
   - **Importante**: Descomente `psycopg2-binary==2.9.9` no `requirements.txt` antes do deploy

6. **Deploy**: O Render fará o deploy automaticamente quando você fizer push no Git

7. **Inicialize o banco de dados**:
   - Após o primeiro deploy, vá em "Shell" no seu Web Service
   - Execute: `python -c "from app import app, db; app.app_context().push(); db.create_all()"`

### 🚂 Deploy no Railway

1. **Crie uma conta no Railway**: https://railway.app

2. **Instale o Railway CLI** (opcional, pode usar o dashboard web):
   ```bash
   npm i -g @railway/cli
   railway login
   ```

3. **Crie um novo projeto**:
   ```bash
   railway init
   railway up
   ```

4. **Adicione PostgreSQL**:
   - No dashboard, clique em "New" → "Database" → "Add PostgreSQL"
   - Railway configurará automaticamente a variável `DATABASE_URL`

5. **Configure variáveis de ambiente**:
   - No dashboard, vá em "Variables"
   - Adicione `SECRET_KEY` (gere uma chave segura)

6. **Deploy**: Railway detectará automaticamente e fará o deploy

### ✈️ Deploy no Fly.io

1. **Instale o Fly CLI**:
   ```bash
   # Windows (PowerShell)
   powershell -Command "iwr https://fly.io/install.ps1 -useb | iex"
   ```

2. **Faça login**:
   ```bash
   fly auth login
   ```

3. **Crie um app**:
   ```bash
   fly launch
   ```

4. **Configure o banco de dados**:
   ```bash
   fly postgres create --name seu-app-db
   fly postgres attach seu-app-db
   ```

5. **Configure variáveis**:
   ```bash
   fly secrets set SECRET_KEY=sua-chave-secreta-aqui
   ```

6. **Deploy**:
   ```bash
   fly deploy
   ```

### 🐍 Deploy no PythonAnywhere

1. **Crie uma conta gratuita**: https://www.pythonanywhere.com

2. **Faça upload dos arquivos** via interface web ou Git

3. **Configure o Web App**:
   - Vá em "Web" → "Add a new web app"
   - Escolha "Manual configuration" → Python 3.10
   - Configure o arquivo WSGI para apontar para `app:app`

4. **Instale dependências**:
   - No Bash console: `pip3.10 install --user -r requirements.txt`

5. **Configure banco de dados**: PythonAnywhere oferece MySQL gratuito, ou você pode usar SQLite

## 🌐 Deploy no Heroku (Alternativa)

### Passo a Passo

1. **Crie uma conta no Heroku** (se ainda não tiver): https://www.heroku.com

2. **Instale o Heroku CLI**: https://devcenter.heroku.com/articles/heroku-cli

3. **Faça login no Heroku**:
```bash
heroku login
```

4. **Crie um novo app no Heroku**:
```bash
heroku create nome-do-seu-app
```

5. **Configure a variável de ambiente SECRET_KEY**:
```bash
heroku config:set SECRET_KEY=sua-chave-secreta-aqui
```
   (Gere uma chave secreta segura, por exemplo usando: `python -c "import secrets; print(secrets.token_hex(32))"`)

6. **Descomente o psycopg2-binary no requirements.txt** antes do deploy:
   - Abra `requirements.txt`
   - Remova o `#` da linha `# psycopg2-binary==2.9.9`
   - Ou renomeie `requirements-heroku.txt` para `requirements.txt`

7. **Adicione o addon PostgreSQL** (gratuito):
```bash
heroku addons:create heroku-postgresql:mini
```

8. **Faça commit das alterações** (se ainda não fez):
```bash
git init
git add .
git commit -m "Initial commit"
```

9. **Faça deploy**:
```bash
git push heroku main
```

10. **Inicialize o banco de dados**:
```bash
heroku run python -c "from app import app, db; app.app_context().push(); db.create_all()"
```

11. **Abra o app**:
```bash
heroku open
```

### Notas Importantes para Heroku

- O Heroku usa PostgreSQL automaticamente através da variável `DATABASE_URL`
- O app está configurado para usar `gunicorn` como servidor web (necessário para produção)
- O arquivo `Procfile` define como o Heroku deve executar a aplicação
- O arquivo `runtime.txt` especifica a versão do Python

## 📱 Uso

1. **Cadastro**: Crie uma conta com usuário, email e senha
2. **Login**: Faça login com suas credenciais
3. **Dashboard**: Veja um resumo do seu mês atual
4. **Rendas**: Adicione suas fontes de renda (salário, freelances, etc.)
5. **Gastos**: Registre seus gastos organizados por categoria
6. **Gráficos**: Visualize estatísticas e tendências dos seus gastos

## 🎨 Categorias de Gastos Padrão

- Alimentação
- Transporte
- Moradia
- Saúde
- Educação
- Lazer
- Compras
- Outros

Você também pode criar categorias personalizadas ao adicionar um gasto.

## 🔒 Segurança

- Senhas são armazenadas com hash (nunca em texto plano)
- Sessões seguras com Flask-Login
- Proteção contra acesso não autorizado aos dados

## 📝 Estrutura do Projeto

```
castor/
├── app.py                 # Aplicação Flask principal
├── requirements.txt       # Dependências Python
├── Procfile              # Configuração para Heroku
├── runtime.txt           # Versão do Python
├── .gitignore           # Arquivos ignorados pelo Git
├── README.md            # Este arquivo
├── templates/           # Templates HTML
│   ├── base.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── rendas.html
│   ├── gastos.html
│   └── graficos.html
└── static/              # Arquivos estáticos
    ├── css/
    │   └── style.css
    └── js/
        └── main.js
```

## 🐛 Solução de Problemas

### Erro ao fazer deploy no Heroku

- Verifique se todas as dependências estão no `requirements.txt`
- Certifique-se de que o `Procfile` está correto
- Verifique os logs: `heroku logs --tail`

### Banco de dados não inicializa

Execute manualmente:
```bash
heroku run python -c "from app import app, db; app.app_context().push(); db.create_all()"
```

### Problemas com PostgreSQL no Heroku

O Heroku pode demorar alguns minutos para provisionar o banco. Aguarde e tente novamente.

## 📄 Licença

Este projeto é de código aberto e está disponível para uso pessoal.

## 🤝 Contribuições

Sinta-se à vontade para sugerir melhorias ou reportar problemas!

---

Desenvolvido com ❤️ usando Flask

