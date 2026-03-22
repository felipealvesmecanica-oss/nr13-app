# ✅ CHECKLIST DE TESTES - Sistema NR 13

## 🎨 INTERFACE (Dark Theme)
- [ ] Fundo principal está escuro (#0f0f0f)
- [ ] Destaque em Azul Ciano (#00D1FF) visível
- [ ] Cards de contato com borda azul ciano
- [ ] Texto branco legível em fundo escuro
- [ ] Watermark "F.A Engenharia" discreto (opacity 0.05)

## 👤 IDENTIDADE E CONTATO
- [ ] Card de contato no topo com:
  - [ ] Nome: Felipe Alves
  - [ ] Telefone: (81) 99753-8656
  - [ ] Email: eng.alvescs@gmail.com
- [ ] Link WhatsApp funciona (wa.me/5581997538656)
- [ ] Número de WhatsApp é +5581997538656

## ⚙️ SIDEBAR - CONFIGURAÇÃO
- [ ] Campo "Nome da Empresa" editável
- [ ] Campo "Setor/Planta" editável
- [ ] Campo "Responsável Técnico" editável
- [ ] Campo "E-mail para Alertas" editável
- [ ] Campo "WhatsApp (incluir +55)" editável
- [ ] Resumo Rápido atualiza após editar

## 📊 DASHBOARD
- [ ] Card "Total de Ativos" exibe número correto
- [ ] Card "A Vencer (90 dias)" exibe número correto
- [ ] Card "Vencidos" mostra em vermelho
- [ ] Card "Conformidade NR 13 (%)" calcula corretamente

## 📋 ABA 1: INVENTÁRIO TÉCNICO
- [ ] Tabela exibe todos os ativos
- [ ] Filtro por Status funciona
- [ ] Filtro por Categoria funciona
- [ ] Data Editor permite edição de células
- [ ] Coluna "Categoria" é dropdown [I, II, III, IV, V]
- [ ] Coluna "Fluído" é dropdown [Ar Comprimido, Amônia, Vapor, Nitrogênio, CO2]
- [ ] Coluna "Status" é dropdown [Ativo, Vencido, Em Manutenção, Desativado]
- [ ] Adição de linhas funciona (+)
- [ ] Deleção de linhas funciona (X)
- [ ] Gráfico "Status dos Equipamentos" exibe
- [ ] Gráfico "Distribuição por Categoria" exibe

## 💡 ABA 2: OPORTUNIDADES (VENDAS)
- [ ] Sistema detecta itens vencidos
- [ ] Alerta visual em vermelho aparece para vencidos
- [ ] Card contém informações:
  - [ ] Tag do equipamento
  - [ ] Tipo de equipamento
  - [ ] Dias vencidos (em vermelho)
  - [ ] Data Próxima Externa
  - [ ] Data Próxima Interna
- [ ] Botão "Enviar WhatsApp" presente
- [ ] Botão leva para wa.me com mensagem pré-preenchida
- [ ] Mensagem contém:
  - [ ] Nome da empresa (dinâmico)
  - [ ] Tag do ativo (dinâmico)
  - [ ] Texto: "solicito orçamento para regularização"
- [ ] Se nenhum vencido, exibe mensagem "✅ Tudo em Dia!"
- [ ] Gráfico de "Dias para Vencimento" exibe

## 🌡️ ABA 3: INSTRUMENTOS
- [ ] Tabela exibe instrumentos
- [ ] Data Editor permite edição
- [ ] Coluna "Tipo" é dropdown
- [ ] Coluna "Status" é dropdown
- [ ] Adição/Deleção de instrumentos funciona

## 📜 ABA 4: AUDITORIA & HISTÓRICO
- [ ] Se houver eventos, tabela exibe:
  - [ ] timestamp
  - [ ] operacao
  - [ ] detalhes
  - [ ] usuario
- [ ] Botão para baixar CSV funciona
- [ ] Se vazio, exibe mensagem "ℹ️ Nenhum evento"

## 💾 ABA 5: EXPORTAR DADOS
- [ ] Botão "Baixar CSV - Ativos" funciona
- [ ] Botão "Baixar CSV - Instrumentos" funciona
- [ ] Botão "Baixar JSON - Relatório Completo" funciona
- [ ] Arquivos baixam com nomes corretos (incluindo data)
- [ ] JSON inclui:
  - [ ] empresa
  - [ ] data_exportacao
  - [ ] ativos
  - [ ] instrumentos
  - [ ] auditoria

## 🔄 AUDITORIA (Detecção de Mudanças)
- [ ] Ao editar uma célula, aviso aparece
- [ ] Histórico registra a modificação
- [ ] Hash MD5 detecta qualquer mudança
- [ ] Timestamp é registrado corretamente
- [ ] Nome do usuário (responsável) é salvo

## 🔗 INTEGRAÇÃO WHATSAPP
- [ ] Link gerado corretamente em wa.me
- [ ] Mensagem não tem caracteres quebrados
- [ ] Acentuação funciona (ã, é, ç, etc)
- [ ] Clique no botão abre WhatsApp
- [ ] Mensagem aparece pré-preenchida

## 🔍 DETECÇÃO DE VENCIMENTO
- [ ] Sistema compara com data 22/03/2026
- [ ] Items com status "Vencido" são detectados
- [ ] Items com data anterior a 22/03/2026 são detectados
- [ ] Cálculo de "dias vencidos" está correto
- [ ] Visual é diferenciado (card vermelho)

## 📱 RESPONSIVIDADE
- [ ] Layout adapta em tela pequena (mobile)
- [ ] Colunas se reorganizam
- [ ] Tabelas scrollam horizontalmente se necessário
- [ ] Buttons permanecem clicáveis

## ⚡ PERFORMANCE
- [ ] App carrega rápido (< 3 segundos)
- [ ] Edição de dados é instantânea
- [ ] Gráficos renderizam sem delay
- [ ] Filtros funcionam sem travamento

---

## 🚀 TESTES DE CENÁRIOS

### Cenário 1: Novo Cliente
1. [ ] Abra sidebar
2. [ ] Preencha dados da empresa
3. [ ] Verifique se nomes aparecem nos cabeçalhos
4. [ ] Envie WhatsApp - mensagem deve ter nome atualizado

### Cenário 2: Item Vencido
1. [ ] Vá para "Inventário Técnico"
2. [ ] Edite Status para "Vencido"
3. [ ] Mude Data Próxima Externa para antes de 22/03/2026
4. [ ] Acesse "Oportunidades"
5. [ ] Item deve aparecer em vermelho com alerta

### Cenário 3: Auditoria
1. [ ] Edite qualquer célula
2. [ ] Verifique se mensagem "Alterações detectadas" aparece
3. [ ] Acesse "Auditoria & Histórico"
4. [ ] Evento deve estar listado
5. [ ] Baixe CSV e verifique

---

## ✨ QUALIDADE FINAL

- [ ] Sem erros de sintaxe
- [ ] Sem erros no console (F12)
- [ ] Código comentado onde necessário
- [ ] Estrutura lógica e clara
- [ ] Performance adequada
- [ ] Design profissional e moderno
- [ ] Todas as funcionalidades solicitadas implementadas
- [ ] Pronto para produção

---

**Status do Projeto**: ✅ PRONTO PARA DEPLOY
**Data de Testes**: 22/03/2026
