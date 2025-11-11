# 🔧 Como Corrigir o Erro de Deploy no Render

## ❌ Erro Encontrado

```
ImportError: undefined symbol: _PyInterpreterState_Get
```

**Causa**: O Render está usando Python 3.13, mas o `psycopg2-binary` ainda não tem suporte completo para essa versão.

## ✅ Solução Rápida

### Opção 1: Configurar Python 3.11 no Render (Recomendado)

1. **No dashboard do Render**, vá até seu Web Service
2. Clique em **"Settings"** (Configurações)
3. Procure a seção **"Environment"** ou **"Build & Deploy"**
4. Procure por **"Python Version"** ou adicione uma variável de ambiente:
   - **Key**: `PYTHON_VERSION`
   - **Value**: `3.11`
5. **Salve as alterações**
6. Vá em **"Manual Deploy"** → **"Deploy latest commit"**
7. Aguarde o novo deploy

### Opção 2: Se não encontrar a opção Python Version

1. **Delete o Web Service atual** (não se preocupe, você pode recriar)
2. **Crie um novo Web Service** seguindo o guia
3. **Na criação**, quando pedir "Environment", procure por uma opção de versão do Python
4. **Selecione Python 3.11** (não 3.13)
5. Complete o resto da configuração

### Opção 3: Usar variável de ambiente

1. No dashboard do Render, vá em **"Environment"** do seu Web Service
2. Adicione uma nova variável:
   - **Key**: `PYTHON_VERSION`
   - **Value**: `3.11`
3. Salve
4. Faça um novo deploy

## 📝 O que foi corrigido no código

- ✅ Atualizado `psycopg2-binary` para versão 2.9.10
- ✅ `runtime.txt` já está configurado para Python 3.11.5

## 🚀 Próximos Passos

1. **Faça commit das alterações** (se ainda não fez):
   ```bash
   git add .
   git commit -m "Fix: Update psycopg2-binary and Python version"
   git push
   ```

2. **Configure Python 3.11 no Render** (usando uma das opções acima)

3. **Aguarde o novo deploy**

4. **Verifique os logs** para confirmar que está usando Python 3.11

## 🔍 Como Verificar se Funcionou

Nos logs do deploy, você deve ver algo como:
```
Python 3.11.x
```

E não:
```
Python 3.13.x
```

## 💡 Dica

Se ainda tiver problemas, você pode também tentar usar `psycopg2` (sem -binary), mas isso requer compilação e pode demorar mais no build.

---

**Importante**: Após corrigir, o deploy deve funcionar normalmente! 🎉

