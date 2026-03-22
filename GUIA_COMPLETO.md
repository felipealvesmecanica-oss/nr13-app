# 📘 Guia Completo - Sistema de Gestão de Ativos NR 13
## F.A Engenharia - Felipe Alves Consultoria e Serviços

---

## 🚀 INSTALAÇÃO E CONFIGURAÇÃO

### Pré-requisitos
```bash
Python 3.8+
pip (gerenciador de pacotes)
```

### Passo 1: Instalar Dependências
```bash
pip install streamlit pandas
```

### Passo 2: Executar a Aplicação
```bash
streamlit run app_nr13_completo.py
```

A aplicação abrirá no navegador em: `http://localhost:8501`

---

## 📋 FUNCIONALIDADES IMPLEMENTADAS

### ✅ 1. Identidade e Contato (OBRIGATÓRIO)
- **WhatsApp Fixo**: +5581997538656
- **Contact Card**: Exibido no topo com nome, telefone e email
- **Dark Theme**: Paleta #0f0f0f com destaque em Azul Ciano (#00D1FF)
- **Link WhatsApp Web**: Clique e dispara conversa automática

### ✅ 2. Aba de Oportunidades (Geração de Negócios)
**Lógica de Detecção de Itens Vencidos:**
- Sistema varre tabela de ativos
- Detecta status "Vencido" ou data anterior a 22/03/2026
- Gera alerta visual em card VERMELHO (#FF6B6B)
- Botão "Enviar Alerta via WhatsApp" com mensagem pré-definida

**Mensagem Padrão:**
```
Olá Felipe, o sistema detectou que a empresa [NOME_DA_EMPRESA] 
possui o ativo [TAG] vencido. Solicito orçamento para regularização.
```

### ✅ 3. Configuração de Cliente (Sidebar)
Campos Mantidos:
- Nome da Empresa
- Setor/Planta
- Responsável Técnico
- E-mail do Cliente
- WhatsApp (com +55)

**Uso Dinâmico**: Todos os dados alimentam cabeçalhos e mensagens automaticamente

### ✅ 4. Auditoria e Rastreabilidade (Histórico)
**Sistema de Auditoria:**
- Detecção de mudanças via hash MD5
- Registro de timestamp, operação, detalhes
- Nome do usuário responsável
- Exportação em CSV

**Tipos de Eventos Registrados:**
- MODIFICAÇÃO: Quando tabela é editada
- CRIAÇÃO: Novos registros
- DELEÇÃO: Registros removidos

### ✅ 5. Interface Técnica Avançada
**Data Editor com Dropdowns:**
- Categoria: [I, II, III, IV, V]
- Fluído: [Ar Comprimido, Amônia, Vapor, Nitrogênio, CO2]
- Status: [Ativo, Vencido, Em Manutenção, Desativado]
- Tipo (Instrumentos): [Manômetro, Válvula de Segurança, Termômetro, Outro]

**Gráficos Implementados:**
- Bar Chart: Status dos Equipamentos
- Bar Chart: Distribuição por Categoria
- Bar Chart: Dias para Vencimento
- Visual de Alertas: Cards com cores customizadas

---

## 🎨 PALETA DE CORES (DARK THEME)

| Elemento | Cor | Código |
|----------|-----|--------|
| Primária (Destaque) | Azul Ciano | #00D1FF |
| Fundo Principal | Escuro | #0f0f0f |
| Cards e Containers | Cinza Escuro | #1a1a1a |
| Texto Principal | Branco | #FFFFFF |
| Sucesso | Verde | #00CC96 |
| Aviso | Laranja | #FFA15A |
| Perigo/Vencido | Vermelho | #FF6B6B |

---

## 📱 INTEGRAÇÃO COM WHATSAPP

### Como Funciona:
1. **Geração de Link**: Sistema cria URL `wa.me/[numero]/text=[mensagem]`
2. **Clique Automático**: Usuário clica no botão "Enviar WhatsApp"
3. **Redirecionamento**: Abre WhatsApp Web (ou App) com mensagem pré-preenchida
4. **Envio Manual**: Usuário confirma e envia

### Exemplo de Link Gerado:
```
https://wa.me/5581997538656?text=Olá%20Felipe%2C%20o%20sistema%20detectou...
```

### Configuração:
- **Número Padrão**: +5581997538656 (Felipe Alves)
- **Número Customizável**: Altere no Sidebar → "WhatsApp (incluir +55)"

---

## 📊 ESTRUTURA DE DADOS

### Tabela: ATIVOS
```
Tag, Tipo de Equipamento, Local, Categoria, Fluído, Classe de Fluído,
Data Próxima Externa, Data Próxima Interna, Fabricante, Modelo,
Ano Fabricação, Status
```

### Tabela: INSTRUMENTOS
```
ID, Tipo, Modelo, Data Calibração, Status
```

### Histórico: AUDITORIA
```
timestamp, operacao, detalhes, usuario
```

---

## 🔐 SEGURANÇA E BOAS PRÁTICAS

### Session State (st.session_state)
- Todos os dados são mantidos em memória durante a sessão
- Para persistência, use banco de dados ou arquivos CSV
- Dados são reinicializados ao recarregar a página

### Auditoria
- Hash MD5 detecta qualquer mudança
- Timestamp registra momento exato
- Usuário responsável é rastreado

### Privacidade
- WhatsApp: Dados enviados apenas em texto (sem rastreamento)
- Email: Não implementado com SMTP (use serviço externo se precisar)

---

## 🛠️ PERSONALIZAÇÃO

### Alterar Cores:
Edite as variáveis no início do arquivo:
```python
PRIMARY_COLOR = "#00D1FF"      # Azul Ciano
SECONDARY_COLOR = "#1f1f1f"    # Dark
SUCCESS_COLOR = "#00CC96"      # Verde
WARNING_COLOR = "#FFA15A"      # Laranja
DANGER_COLOR = "#FF6B6B"       # Vermelho
TEXT_LIGHT = "#FFFFFF"         # Branco
```

### Alterar Número de WhatsApp:
No topo do arquivo, procure:
```python
# Sidebar
whatsapp_default = "+5581997538656"
```

### Adicionar Novos Campos:
1. Adicione coluna ao DataFrame inicial
2. Configure no `column_config` do `st.data_editor`
3. Atualize a função `gerar_hash_dataframe` se necessário

---

## 📈 RELATÓRIOS E EXPORTAÇÃO

### Formatos Disponíveis:
1. **CSV** - Compatível com Excel
2. **JSON** - Completo com auditoria

### Como Exportar:
1. Acesse aba "☁️ Exportar Dados"
2. Clique em "📥 Baixar CSV" ou "📥 Baixar JSON"
3. Arquivo baixa automaticamente

---

## 🐛 TROUBLESHOOTING

### Problema: Não consegui instalar o Streamlit
**Solução:**
```bash
python -m pip install --upgrade pip
pip install streamlit pandas
```

### Problema: Página fica em branco
**Solução:** Abra o console (F12) e verifique erros. Reinicie com:
```bash
streamlit run app_nr13_completo.py --logger.level=debug
```

### Problema: WhatsApp não abre
**Solução:** 
- Verifique se o número tem o +55 (código Brasil)
- Tente copiar o link manualmente: `https://wa.me/5581997538656`
- Certifique-se de ter WhatsApp Web ativo

### Problema: Dados desaparecem ao recarregar
**Solução:** Normal! Para persistência, salve em CSV ou banco de dados:
```python
st.session_state.dados_ativos.to_csv('ativos.csv', index=False)
```

---

## 📞 SUPORTE

**Felipe Alves Consultoria e Serviços**
- 📱 WhatsApp: (81) 99753-8656
- 📧 Email: eng.alvescs@gmail.com
- 🌐 Web: https://wa.me/5581997538656

---

## 📝 VERSÃO E CHANGELOG

### v1.0.0 (Março 2026)
- ✅ Sistema completo implementado
- ✅ Dark Theme com Azul Ciano
- ✅ Integração WhatsApp
- ✅ Auditoria com histórico
- ✅ Data Editor com dropdowns
- ✅ Detecção de vencimentos
- ✅ Exportação de dados

---

**Desenvolvido com ❤️ por Felipe Alves Consultoria e Serviços**
