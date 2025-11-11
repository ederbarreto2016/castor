# 🚀 Guia Passo a Passo - Deploy no Render

Este guia vai te ajudar a fazer o deploy da sua aplicação de controle de gastos no Render.

## 📋 Pré-requisitos

1. ✅ Conta no GitHub (gratuita) - https://github.com
2. ✅ Conta no Render (gratuita) - https://render.com
3. ✅ Git instalado (opcional, pode usar interface web do GitHub)

## 🔧 Passo 1: Preparar o Repositório no GitHub

### Opção A: Usando Git (Recomendado)

1. **Instale o Git** (se ainda não tiver):
   - Windows: https://git-scm.com/download/win
   - Ou use o GitHub Desktop: https://desktop.github.com

2. **Inicialize o repositório**:
   ```bash
   git init
   git add .
   git commit -m "Initial commit - Controle de Gastos"
   ```

3. **Crie um repositório no GitHub**:
   - Acesse: https://github.com/new
   - Escolha um nome (ex: `controle-gastos`)
   - NÃO marque "Initialize with README"
   - Clique em "Create repository"

4. **Conecte e faça push**:
   ```bash
   git remote add origin https://github.com/SEU-USUARIO/controle-gastos.git
   git branch -M main
   git push -u origin main
   ```

### Opção B: Usando Interface Web do GitHub

1. Acesse: https://github.com/new
2. Crie um novo repositório
3. Use o botão "uploading an existing file"
4. Arraste todos os arquivos do projeto
5. Faça commit

## 🌐 Passo 2: Criar Conta no Render

1. Acesse: https://render.com
2. Clique em "Get Started for Free"
3. Faça login com sua conta do GitHub (mais fácil)

## 🗄️ Passo 3: Criar Banco de Dados PostgreSQL

1. No dashboard do Render, clique em **"New +"** → **"PostgreSQL"**

2. Configure:
   - **Name**: `controle-gastos-db` (ou qualquer nome)
   - **Database**: `controle_gastos`
   - **User**: `controle_gastos_user`
   - **Region**: Escolha o mais próximo de você (ex: `Oregon (US West)`)
   - **PostgreSQL Version**: Deixe o padrão
   - **Plan**: **Free**

3. Clique em **"Create Database"**

4. **IMPORTANTE**: Copie a **"Internal Database URL"** (você vai precisar depois)
   - Ela será algo como: `postgresql://user:password@hostname/dbname`

## 🚀 Passo 4: Criar Web Service

1. No dashboard, clique em **"New +"** → **"Web Service"**

2. **Conecte seu repositório GitHub**:
   - Se ainda não conectou, autorize o Render a acessar seus repositórios
   - Selecione o repositório `controle-gastos` (ou o nome que você escolheu)

3. **Configure o serviço**:
   - **Name**: `controle-gastos` (ou qualquer nome)
   - **Region**: Mesma região do banco de dados
   - **Branch**: `main` (ou `master`)
   - **Root Directory**: Deixe vazio (ou `/` se pedir)
   - **Environment**: `Python 3`
   - **Python Version**: `3.11` (IMPORTANTE: Selecione Python 3.11, não 3.13)
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`
   - **Plan**: **Free**

4. **Configure as Variáveis de Ambiente**:
   - Clique em "Advanced" → "Add Environment Variable"
   - Adicione:
     - **Key**: `SECRET_KEY`
     - **Value**: Gere uma chave segura executando:
       ```bash
       python -c "import secrets; print(secrets.token_hex(32))"
       ```
     - Clique em "Add"
   
   - Adicione outra:
     - **Key**: `DATABASE_URL`
     - **Value**: Cole a **Internal Database URL** que você copiou do PostgreSQL
     - Clique em "Add"

5. Clique em **"Create Web Service"**

## ⏳ Passo 5: Aguardar o Deploy

1. O Render vai começar a fazer o build automaticamente
2. Você verá os logs em tempo real
3. Isso pode levar 3-5 minutos na primeira vez
4. Aguarde até ver "Your service is live" ✅

## 🗃️ Passo 6: Inicializar o Banco de Dados

1. No dashboard do seu Web Service, vá em **"Shell"** (menu lateral)

2. Execute o comando:
   ```bash
   python -c "from app import app, db; app.app_context().push(); db.create_all()"
   ```

3. Você deve ver uma mensagem de sucesso (ou nenhum erro)

## ✅ Passo 7: Testar a Aplicação

1. Clique no link do seu app (algo como: `https://controle-gastos.onrender.com`)

2. **Primeira vez pode demorar**:
   - Se o app estiver "dormindo" (após 15min inativo), a primeira requisição pode levar ~30 segundos
   - Isso é normal no plano gratuito

3. Teste:
   - Crie uma conta
   - Faça login
   - Adicione uma renda
   - Adicione um gasto
   - Veja os gráficos

## 🔄 Deploy Automático

A partir de agora, sempre que você fizer `git push` no GitHub, o Render fará deploy automaticamente!

## 🐛 Solução de Problemas

### Erro: "undefined symbol: _PyInterpreterState_Get" ou erro com psycopg2
- **Causa**: Render está usando Python 3.13 que não é totalmente compatível com psycopg2-binary
- **Solução**: 
  1. No dashboard do Render, vá em "Settings" do seu Web Service
  2. Procure por "Python Version" ou "Environment Variables"
  3. Adicione uma variável de ambiente: `PYTHON_VERSION=3.11`
  4. Ou na criação do serviço, certifique-se de selecionar Python 3.11 (não 3.13)
  5. Faça um novo deploy

### Erro: "Module not found"
- Verifique se todas as dependências estão no `requirements.txt`
- Verifique os logs do build no Render

### Erro: "Database connection failed"
- Verifique se a `DATABASE_URL` está correta
- Use a **Internal Database URL** (não a External)
- Verifique se o banco de dados está criado

### App não inicia
- Verifique se o `Start Command` está correto: `gunicorn app:app`
- Verifique os logs em "Logs" no dashboard

### App muito lento na primeira requisição
- Normal no plano gratuito (app "dorme" após 15min)
- Considere usar um serviço de "ping" para manter ativo (ex: UptimeRobot)

## 📝 Checklist Final

- [ ] Repositório criado no GitHub
- [ ] Código enviado para o GitHub
- [ ] Conta criada no Render
- [ ] Banco PostgreSQL criado
- [ ] Internal Database URL copiada
- [ ] Web Service criado
- [ ] Variáveis de ambiente configuradas (SECRET_KEY e DATABASE_URL)
- [ ] Deploy concluído com sucesso
- [ ] Banco de dados inicializado
- [ ] App funcionando corretamente

## 🎉 Pronto!

Sua aplicação está no ar! Compartilhe o link com quem quiser.

**Dica**: Adicione o link aos favoritos do celular para acesso rápido! 📱

