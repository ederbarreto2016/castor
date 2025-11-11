# 🚀 Guia de Deploy - Alternativas Gratuitas ao Heroku

Este guia compara as melhores opções gratuitas para hospedar sua aplicação de controle de gastos.

## 📊 Comparação Rápida

| Plataforma | PostgreSQL Grátis | Fácil de Usar | Limites do Plano Grátis |
|------------|-------------------|---------------|-------------------------|
| **Render** | ✅ Sim | ⭐⭐⭐⭐⭐ | 750h/mês, dorme após 15min inativo |
| **Railway** | ✅ Sim | ⭐⭐⭐⭐⭐ | $5 crédito/mês (suficiente para apps pequenos) |
| **Fly.io** | ✅ Sim | ⭐⭐⭐⭐ | 3 VMs compartilhadas grátis |
| **PythonAnywhere** | ❌ (MySQL grátis) | ⭐⭐⭐ | 1 app web, limitado |
| **Heroku** | ✅ Sim | ⭐⭐⭐⭐ | Muito limitado atualmente |

## 🏆 Recomendações

### Para Iniciantes: **Render** ou **Railway**
- Interface web muito intuitiva
- Deploy automático via Git
- PostgreSQL incluído
- Documentação excelente

### Para Performance: **Fly.io**
- Servidores globais (menor latência)
- Mais recursos no plano grátis
- Boa para apps com muitos usuários

### Para Aprendizado: **PythonAnywhere**
- Especializado em Python
- Bom para testes e aprendizado
- Interface simples

## ⚠️ Limitações dos Planos Gratuitos

### Render
- App "dorme" após 15 minutos de inatividade
- Primeira requisição após dormir pode demorar ~30 segundos
- 750 horas de execução por mês (suficiente para 24/7 por ~31 dias)

### Railway
- $5 de crédito grátis por mês
- Pode esgotar rapidamente se o app ficar sempre ativo
- Ideal para apps com pouco tráfego

### Fly.io
- 3 VMs compartilhadas grátis
- Requer mais configuração inicial
- Melhor para quem já tem experiência

## 💡 Dicas para Economizar Recursos

1. **Use SQLite localmente** - Não precisa de PostgreSQL para desenvolvimento
2. **Monitore o uso** - Verifique os logs e métricas regularmente
3. **Otimize o código** - Apps mais leves consomem menos recursos
4. **Use cache quando possível** - Reduz processamento

## 🔄 Migrando entre Plataformas

Todas as plataformas usam:
- `requirements.txt` para dependências
- Variáveis de ambiente para configuração
- PostgreSQL via `DATABASE_URL`

Para migrar:
1. Exporte os dados do banco atual
2. Configure a nova plataforma
3. Importe os dados
4. Atualize o DNS (se usar domínio customizado)

## 📝 Checklist de Deploy

Antes de fazer deploy em qualquer plataforma:

- [ ] Descomente `psycopg2-binary==2.9.9` no `requirements.txt`
- [ ] Configure `SECRET_KEY` (gere uma chave segura)
- [ ] Configure `DATABASE_URL` (geralmente automático)
- [ ] Teste localmente primeiro
- [ ] Inicialize o banco de dados após o deploy
- [ ] Teste todas as funcionalidades no ambiente de produção

## 🆘 Suporte

- **Render**: https://render.com/docs
- **Railway**: https://docs.railway.app
- **Fly.io**: https://fly.io/docs
- **PythonAnywhere**: https://help.pythonanywhere.com

---

**Dica Final**: Comece com Render ou Railway - são as mais fáceis e têm bons planos gratuitos!

