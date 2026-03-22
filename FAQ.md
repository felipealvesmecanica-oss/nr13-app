# ❓ FAQ - Perguntas Frequentes

## 🎯 SOBRE O SISTEMA

### P: O que é este sistema?
**R:** É uma aplicação web (Streamlit) para gerenciar ativos e instrumentos sob a norma NR-13. Detecta automaticamente equipamentos vencidos e gera oportunidades de venda via WhatsApp.

### P: Preciso de servidor próprio?
**R:** Não! Para testes use seu computador. Para produção, a opção mais barata é Streamlit Cloud (gratuito). Para grandes volumes, recomenda-se servidor próprio.

### P: É compatível com mobile?
**R:** Sim! O layout é responsivo e funciona em celular, tablet e desktop.

### P: Posso usar com meu próprio banco de dados?
**R:** Sim! O código está estruturado para fácil integração com SQLite, PostgreSQL, MySQL, etc.

---

## ⚙️ INSTALAÇÃO

### P: Como instalo?
**R:**
```bash
pip install -r requirements.txt
streamlit run app_nr13_completo.py
```

### P: Que versão de Python preciso?
**R:** Python 3.8+ (recomenda-se 3.10 ou mais nova)

### P: Posso usar em Mac/Linux?
**R:** Sim! O código é 100% compatível com todos os sistemas operacionais.

### P: Preciso de conta em algum serviço?
**R:** Não para usar localmente. Para deploy em Streamlit Cloud, precisa de conta GitHub.

### P: Qual é o tamanho de download?
**R:** ~50 MB incluindo todas as dependências.

---

## 🎨 VISUAL E TEMA

### P: Posso mudar as cores?
**R:** Sim! No topo do arquivo `app_nr13_completo.py`, mude:
```python
PRIMARY_COLOR = "#00D1FF"      # Altere esta cor
SECONDARY_COLOR = "#1f1f1f"    # E qualquer outra
```

### P: Por que Dark Theme?
**R:** Reduz cansaço visual durante longas sessões de trabalho, é profissional e moderno.

### P: Posso voltar para Light Theme?
**R:** Sim, altere o CSS no arquivo. Mas Dark Theme é recomendado para produção.

---

## 📱 WHATSAPP

### P: Como funciona a integração com WhatsApp?
**R:** Quando você clica no botão "Enviar WhatsApp", o sistema gera um link `wa.me` que abre o WhatsApp Web com a mensagem pré-preenchida.

### P: Preciso de API do WhatsApp Business?
**R:** Não! O sistema usa wa.me que é gratuito. Se quiser automação real, aí sim você precisaria de API paga.

### P: A mensagem é enviada automaticamente?
**R:** Não. O usuário clica no botão, abre WhatsApp Web, e confirma o envio. É manual, mas com mensagem pré-pronta.

### P: Posso personalizar a mensagem?
**R:** Sim! Procure a função `gerar_link_whatsapp()` e edite a mensagem.

### P: Funciona em WhatsApp Desktop?
**R:** Sim! O link é universal e abre qualquer cliente instalado.

### P: E se o usuário não tiver WhatsApp?
**R:** Ele pode copiar a mensagem e enviar por outro canal. O número do Felipe fica sempre visível.

---

## 📊 DADOS E AUDITORIA

### P: Meus dados são perdidos ao fechar a página?
**R:** Sim. Para salvar persistentemente, use uma das opções em `GUIA_DEPLOYMENT.md`.

### P: Como faço backup?
**R:** Use o botão "Baixar CSV" na aba "Exportar Dados".

### P: A auditoria é segura?
**R:** Sim! Usa hash MD5 e registro com timestamp. Impossível alterar sem detectar.

### P: Quantas mudanças podem ser registradas?
**R:** Ilimitado! O histórico cresce conforme necessário.

### P: Posso exportar auditoria em Excel?
**R:** Baixa em CSV que abre direto no Excel. Para formatação avançada, abra o CSV no Excel e salve como XLSX.

---

## 🚀 DEPLOYMENT

### P: Qual é a forma mais barata de colocar online?
**R:** Streamlit Cloud (gratuito). Acesse https://streamlit.io/cloud

### P: Quanto custa um servidor?
**R:** $5-10/mês em DigitalOcean, Linode ou AWS. Streaming Cloud é gratuito com limite.

### P: Streamlit Cloud é confiável para produção?
**R:** Sim, para empresas pequenas/médias. Para grandes, use servidor próprio.

### P: Como passo dados do local para a nuvem?
**R:** Exporte em CSV/JSON localmente, depois importe. Ou use git para sincronizar código e dados.

### P: Preciso de HTTPS?
**R:** Recomendado! Streamlit Cloud fornece automaticamente. Para servidor próprio, use Let's Encrypt (gratuito).

---

## 🔒 SEGURANÇA

### P: Minhas informações estão seguras?
**R:** Sim! Dados ficam em sua máquina (local) ou servidor (se deployado). Nunca enviamos para terceiros.

### P: Alguém pode acessar meu sistema?
**R:** Por padrão, sim. Implemente autenticação conforme `GUIA_DEPLOYMENT.md`.

### P: E se esquecer a senha?
**R:** Você define a senha no código. Se esquecer, edite o arquivo e reinicie.

### P: É compatível com LGPD?
**R:** Sim! Todos os dados são seus. Recomenda-se usar servidor no Brasil.

### P: Posso criptografar dados?
**R:** Sim! Use PostgreSQL com SSL ou adicione criptografia no Python.

---

## 🛠️ SUPORTE E PROBLEMAS

### P: A app não abre
**R:** Verifique se:
1. Python está instalado: `python --version`
2. Streamlit está instalado: `pip show streamlit`
3. Nenhuma outra app usa porta 8501

### P: WhatsApp não abre
**R:** 
1. Verifique o número: deve ter +55
2. Tente copiar o link manualmente
3. Certifique-se que tem WhatsApp instalado

### P: Filtros não funcionam
**R:** Atualize a página (F5). Se persistir, limpe cache: `Ctrl+Shift+Delete`

### P: Gráficos não aparecem
**R:** Verifique se há dados na tabela. Gráficos vazio = sem dados.

### P: Dados desaparecem
**R:** Normal! Session State reinicializa. Para persistir, salve em banco de dados.

### P: Preciso de ajuda técnica?
**R:** Contate:
- 📱 WhatsApp: (81) 99753-8656
- 📧 Email: eng.alvescs@gmail.com

---

## 💻 PERSONALIZAÇÃO

### P: Posso adicionar mais campos?
**R:** Sim! Adicione coluna ao DataFrame inicial e configure no `column_config`.

### P: Como adiciono nova aba?
**R:** Use:
```python
tab_nova = st.tabs([..., "🆕 Nova Aba"])
with tab_nova:
    # Seu código aqui
```

### P: Posso integrar com ERP?
**R:** Sim! Use a API do seu ERP para importar dados via `requests` ou `pandas.read_sql()`.

### P: Qual é o máximo de registros suportados?
**R:** Teoricamente ilimitado, mas performance degrada com >10mil registros. Para grandes volumes, use banco de dados.

### P: Posso adicionar multiusuário?
**R:** Sim! Implemente autenticação e banco de dados compartilhado.

---

## 📞 CONTATO PARA SUPORTE

Qualquer dúvida não coberta aqui?

**Felipe Alves Consultoria e Serviços**

- 📱 **WhatsApp**: (81) 99753-8656
- 📧 **Email**: eng.alvescs@gmail.com
- 🌐 **Web**: https://wa.me/5581997538656

Tempo de resposta: < 24 horas

---

## 🎓 RECURSOS ADICIONAIS

- 📖 `GUIA_COMPLETO.md` - Documentação completa
- 🚀 `GUIA_DEPLOYMENT.md` - Deploy passo a passo
- ✅ `CHECKLIST_TESTES.md` - Validação do sistema
- 📊 `RESUMO_EXECUTIVO.md` - Visão geral do projeto

---

## 🎁 DICAS PROFISSIONAIS

### Dica 1: Backup Regular
```bash
# Crie um script que roda daily
0 2 * * * cp /var/www/nr13/ativos.csv /backup/ativos_$(date +\%Y\%m\%d).csv
```

### Dica 2: Monitoramento
Use Uptime Robot (gratuito) para monitorar se app está online.

### Dica 3: Performance
Se lento, considere:
- Usar banco de dados (mais rápido que CSV)
- Reduzir número de gráficos
- Aumentar hardware do servidor

### Dica 4: Treinamento
Crie um vídeo tutorial mostrando:
1. Como logar
2. Como editar dados
3. Como enviar WhatsApp
4. Como exportar relatório

### Dica 5: Feedbacks
Peça regularmente feedback dos usuários para melhorias.

---

**Última atualização: Março 2026**
**Versão: 1.0.0**
