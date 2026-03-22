import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
import json
import hashlib
from io import StringIO

# ============================================================================
# CONFIGURAÇÕES GLOBAIS E INICIALIZAÇÃO
# ============================================================================

st.set_page_config(
    page_title="Gestão NR 13 - F.A Engenharia",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- PALETA DE CORES (Dark Theme + Azul Ciano) ---
PRIMARY_COLOR = "#00D1FF"  # Azul Ciano
SECONDARY_COLOR = "#1f1f1f"  # Dark
SUCCESS_COLOR = "#00CC96"
WARNING_COLOR = "#FFA15A"
DANGER_COLOR = "#FF6B6B"
TEXT_LIGHT = "#FFFFFF"

# --- CSS DARK THEME AVANÇADO ---
st.markdown(f"""
    <style>
    :root {{
        --primary-color: {PRIMARY_COLOR};
        --secondary-color: {SECONDARY_COLOR};
        --text-light: {TEXT_LIGHT};
    }}
    
    /* Fundo Global */
    .stApp {{
        background-color: #0f0f0f;
        color: {TEXT_LIGHT};
    }}
    
    /* Containers */
    .stContainer {{
        background-color: #1a1a1a;
        border: 1px solid {PRIMARY_COLOR};
        border-radius: 8px;
        padding: 15px;
    }}
    
    /* Headers */
    h1, h2, h3 {{
        color: {PRIMARY_COLOR};
        font-weight: 700;
    }}
    
    /* Cards de Contato */
    .contact-card {{
        background: linear-gradient(135deg, #1a1a1a 0%, #0f0f0f 100%);
        border-left: 4px solid {PRIMARY_COLOR};
        padding: 15px;
        border-radius: 8px;
        margin-bottom: 10px;
    }}
    
    .contact-card-title {{
        color: {PRIMARY_COLOR};
        font-weight: 700;
        font-size: 18px;
    }}
    
    .contact-card-info {{
        color: {TEXT_LIGHT};
        font-size: 14px;
        margin-top: 5px;
    }}
    
    /* Alertas Visuais */
    .alert-vencido {{
        background-color: rgba(255, 107, 107, 0.1);
        border: 2px solid {DANGER_COLOR};
        border-radius: 8px;
        padding: 15px;
        margin: 10px 0;
    }}
    
    .alert-aviso {{
        background-color: rgba(255, 161, 90, 0.1);
        border: 2px solid {WARNING_COLOR};
        border-radius: 8px;
        padding: 15px;
        margin: 10px 0;
    }}
    
    .alert-ok {{
        background-color: rgba(0, 204, 150, 0.1);
        border: 2px solid {SUCCESS_COLOR};
        border-radius: 8px;
        padding: 15px;
        margin: 10px 0;
    }}
    
    /* Botões */
    .stButton > button {{
        background-color: {PRIMARY_COLOR};
        color: #000;
        font-weight: 700;
        border-radius: 6px;
        padding: 10px 20px;
    }}
    
    .stButton > button:hover {{
        background-color: #00A8CC;
        color: {TEXT_LIGHT};
    }}
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {{
        gap: 5px;
    }}
    
    .stTabs [data-baseweb="tab"] {{
        background-color: #1a1a1a;
        border-bottom: 2px solid #333;
        color: {TEXT_LIGHT};
    }}
    
    .stTabs [aria-selected="true"] {{
        border-bottom: 3px solid {PRIMARY_COLOR};
        color: {PRIMARY_COLOR};
    }}
    
    /* Tabelas */
    .dataframe {{
        background-color: #1a1a1a;
        color: {TEXT_LIGHT};
    }}
    
    /* Sidebar */
    .stSidebar {{
        background-color: #0f0f0f;
        border-right: 2px solid {PRIMARY_COLOR};
    }}
    
    /* Watermark */
    .watermark {{
        position: fixed;
        bottom: 15px;
        right: 15px;
        opacity: 0.05;
        z-index: -1;
        font-size: 48px;
        font-weight: bold;
        color: {PRIMARY_COLOR};
    }}
    </style>
    <div class="watermark">F.A Engenharia</div>
""", unsafe_allow_html=True)

# ============================================================================
# INICIALIZAÇÃO DO SESSION STATE
# ============================================================================

def init_session_state():
    """Inicializa todas as variáveis de sessão necessárias"""
    if 'dados_ativos' not in st.session_state:
        st.session_state.dados_ativos = pd.DataFrame({
            "Tag": ["VP-1.212087", "VP-01/509", "VP-02/1902"],
            "Tipo de Equipamento": ["Vaso de Pressão Schulz", "Vaso de Pressão Mebrafe", "Vaso de Pressão Mebrafe"],
            "Local": ["Oficina", "Sala de Máquinas", "Sala de Máquinas"],
            "Categoria": ["V", "II", "III"],
            "Fluído": ["Ar Comprimido", "Amônia", "Amônia"],
            "Classe de Fluído": ["C", "A", "A"],
            "Data Próxima Externa": [
                datetime(2025, 8, 24),
                datetime(2025, 4, 18),
                datetime(2025, 8, 27)
            ],
            "Data Próxima Interna": [
                datetime(2027, 8, 14),
                datetime(2027, 4, 8),
                datetime(2027, 8, 17)
            ],
            "Fabricante": ["Schulz", "Mebrafe", "Mebrafe"],
            "Modelo": ["Model X", "Model B1", "Model B2"],
            "Ano Fabricação": [2021, 2011, 2011],
            "Status": ["Vencido", "Vencido", "Vencido"]
        })
    
    if 'dados_instrumentos' not in st.session_state:
        st.session_state.dados_instrumentos = pd.DataFrame({
            "ID": ["INSTR-001", "INSTR-002"],
            "Tipo": ["Manômetro", "Válvula de Segurança"],
            "Modelo": ["0-10 bar", "PSV-100"],
            "Data Calibração": [datetime(2024, 8, 15), datetime(2024, 12, 10)],
            "Status": ["Ativo", "Ativo"]
        })
    
    if 'historico_auditoria' not in st.session_state:
        st.session_state.historico_auditoria = []
    
    if 'hash_anterior_ativos' not in st.session_state:
        st.session_state.hash_anterior_ativos = None
    
    if 'hash_anterior_instrumentos' not in st.session_state:
        st.session_state.hash_anterior_instrumentos = None
    
    if 'config_cliente' not in st.session_state:
        st.session_state.config_cliente = {
            "empresa": "Minha Empresa LTDA",
            "setor": "Planta Principal",
            "responsavel": "João Silva",
            "email": "joao@empresa.com.br",
            "whatsapp": "+5581997538656"
        }

init_session_state()

# ============================================================================
# FUNÇÕES UTILITÁRIAS
# ============================================================================

def gerar_hash_dataframe(df):
    """Gera hash MD5 de um DataFrame para auditoria"""
    df_str = pd.util.hash_pandas_object(df, index=True).values
    return hashlib.md5(str(df_str).encode()).hexdigest()

def registrar_auditoria(operacao, detalhes):
    """Registra operação na auditoria"""
    timestamp = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    st.session_state.historico_auditoria.append({
        "timestamp": timestamp,
        "operacao": operacao,
        "detalhes": detalhes,
        "usuario": st.session_state.config_cliente["responsavel"]
    })

def detectar_mudancas_dataframe(df_novo, hash_anterior, nome_df):
    """Detecta mudanças em um DataFrame"""
    hash_novo = gerar_hash_dataframe(df_novo)
    
    if hash_anterior is not None and hash_anterior != hash_novo:
        mudancas = f"Alterações detectadas em {nome_df}"
        registrar_auditoria("MODIFICAÇÃO", mudancas)
        return True
    
    return False

def calcular_dias_vencimento(data_inspecao):
    """Calcula dias para vencimento (baseado em 22/03/2026)"""
    data_referencia = datetime(2026, 3, 22)
    dias = (data_inspecao - data_referencia).days
    return dias

def gerar_link_whatsapp(telefone, mensagem):
    """Gera link WhatsApp Web"""
    import urllib.parse
    msg_encoded = urllib.parse.quote(mensagem)
    telefone_clean = telefone.replace("+", "").replace("-", "").replace(" ", "")
    return f"https://wa.me/{telefone_clean}?text={msg_encoded}"

def verificar_itens_vencidos(df_ativos):
    """Retorna lista de itens vencidos"""
    itens_vencidos = []
    for idx, row in df_ativos.iterrows():
        dias_ext = calcular_dias_vencimento(row["Data Próxima Externa"])
        dias_int = calcular_dias_vencimento(row["Data Próxima Interna"])
        
        if dias_ext <= 0 or dias_int <= 0:
            itens_vencidos.append({
                "tag": row["Tag"],
                "tipo": row["Tipo de Equipamento"],
                "dias_vencidos": min(dias_ext, dias_int),
                "proxima_ext": row["Data Próxima Externa"],
                "proxima_int": row["Data Próxima Interna"]
            })
    
    return itens_vencidos

# ============================================================================
# CABEÇALHO PRINCIPAL COM CONTATO FIXO
# ============================================================================

col_titulo, col_contato = st.columns([2, 1])

with col_titulo:
    st.markdown("<h1 style='color: #00D1FF;'>🛡️ Portal de Gestão de Ativos NR 13</h1>", unsafe_allow_html=True)
    st.markdown("*Sistema inteligente desenvolvido por Felipe Alves Consultoria e Serviços*")

with col_contato:
    st.markdown(f"""
    <div class="contact-card">
        <div class="contact-card-title">📞 Felipe Alves</div>
        <div class="contact-card-info">
            <b>WhatsApp:</b> (81) 99753-8656<br>
            <b>Email:</b> eng.alvescs@gmail.com<br>
            <a href="https://wa.me/5581997538656" target="_blank" style="color: #00D1FF; text-decoration: none;">
                💬 Enviar WhatsApp →
            </a>
        </div>
    </div>
    """, unsafe_allow_html=True)

st.divider()

# ============================================================================
# SIDEBAR: CONFIGURAÇÃO DO CLIENTE
# ============================================================================

with st.sidebar:
    st.markdown("<h2 style='color: #00D1FF;'>⚙️ Configuração</h2>", unsafe_allow_html=True)
    
    with st.expander("📋 Dados da Empresa", expanded=True):
        st.session_state.config_cliente["empresa"] = st.text_input(
            "Nome da Empresa",
            value=st.session_state.config_cliente["empresa"]
        )
        st.session_state.config_cliente["setor"] = st.text_input(
            "Setor/Planta",
            value=st.session_state.config_cliente["setor"]
        )
        st.session_state.config_cliente["responsavel"] = st.text_input(
            "Responsável Técnico",
            value=st.session_state.config_cliente["responsavel"]
        )
        st.session_state.config_cliente["email"] = st.text_input(
            "E-mail para Alertas",
            value=st.session_state.config_cliente["email"]
        )
        st.session_state.config_cliente["whatsapp"] = st.text_input(
            "WhatsApp (incluir +55)",
            value=st.session_state.config_cliente["whatsapp"]
        )
    
    st.divider()
    
    st.markdown(f"""
    <div style="background-color: #1a1a1a; padding: 10px; border-radius: 8px; border-left: 4px solid #00D1FF;">
        <b style="color: #00D1FF;">📊 Resumo Rápido</b><br>
        <small>
        Empresa: {st.session_state.config_cliente['empresa']}<br>
        Responsável: {st.session_state.config_cliente['responsavel']}<br>
        Total Ativos: {len(st.session_state.dados_ativos)}<br>
        Vencidos: {len(verificar_itens_vencidos(st.session_state.dados_ativos))}
        </small>
    </div>
    """, unsafe_allow_html=True)

# ============================================================================
# DASHBOARD EXECUTIVO
# ============================================================================

st.markdown(f"<h2 style='color: #00D1FF;'>📊 Dashboard - {st.session_state.config_cliente['empresa']}</h2>", 
            unsafe_allow_html=True)

# Cards de Métricas
m1, m2, m3, m4 = st.columns(4)

total_ativos = len(st.session_state.dados_ativos)
itens_vencidos = len(verificar_itens_vencidos(st.session_state.dados_ativos))
vencer_90_dias = len([x for x in st.session_state.dados_ativos.iterrows() 
                       if 0 < calcular_dias_vencimento(x[1]["Data Próxima Externa"]) <= 90])

# Cálculo de conformidade
conformidade = ((total_ativos - itens_vencidos) / total_ativos * 100) if total_ativos > 0 else 0

with m1:
    st.metric("📦 Total de Ativos", total_ativos)

with m2:
    st.metric("⏰ A Vencer (90 dias)", vencer_90_dias)

with m3:
    st.metric("🔴 Vencidos", itens_vencidos, delta_color="inverse")

with m4:
    st.metric("✅ Conformidade NR 13", f"{conformidade:.0f}%")

st.divider()

# ============================================================================
# NAVEGAÇÃO POR ABAS
# ============================================================================

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📋 Inventário Técnico",
    "💡 Oportunidades (Vendas)",
    "🌡️ Instrumentos",
    "📜 Auditoria & Histórico",
    "☁️ Exportar Dados"
])

# --- ABA 1: INVENTÁRIO TÉCNICO ---
with tab1:
    st.markdown("<h3 style='color: #00D1FF;'>📋 Base de Dados de Ativos</h3>", unsafe_allow_html=True)
    
    col_filtro1, col_filtro2 = st.columns(2)
    with col_filtro1:
        filtro_status = st.multiselect(
            "Filtrar por Status",
            options=st.session_state.dados_ativos["Status"].unique(),
            default=st.session_state.dados_ativos["Status"].unique()
        )
    with col_filtro2:
        filtro_categoria = st.multiselect(
            "Filtrar por Categoria",
            options=st.session_state.dados_ativos["Categoria"].unique(),
            default=st.session_state.dados_ativos["Categoria"].unique()
        )
    
    # Aplicar filtros
    df_filtrado = st.session_state.dados_ativos[
        (st.session_state.dados_ativos["Status"].isin(filtro_status)) &
        (st.session_state.dados_ativos["Categoria"].isin(filtro_categoria))
    ].copy()
    
    # Data editor com configuração avançada
    st.markdown("**Edite os dados abaixo (clique nas células):**")
    
    column_config = {
        "Tag": st.column_config.TextColumn("Tag", width="medium"),
        "Tipo de Equipamento": st.column_config.TextColumn("Tipo", width="medium"),
        "Local": st.column_config.TextColumn("Local", width="small"),
        "Categoria": st.column_config.SelectboxColumn(
            "Categoria",
            options=["I", "II", "III", "IV", "V"],
            width="small"
        ),
        "Fluído": st.column_config.SelectboxColumn(
            "Fluído",
            options=["Ar Comprimido", "Amônia", "Vapor", "Nitrogênio", "CO2"],
            width="medium"
        ),
        "Classe de Fluído": st.column_config.TextColumn("Classe", width="small"),
        "Data Próxima Externa": st.column_config.DateColumn("Próx. Externa"),
        "Data Próxima Interna": st.column_config.DateColumn("Próx. Interna"),
        "Status": st.column_config.SelectboxColumn(
            "Status",
            options=["Ativo", "Vencido", "Em Manutenção", "Desativado"],
            width="small"
        ),
    }
    
    df_editado = st.data_editor(
        df_filtrado,
        column_config=column_config,
        use_container_width=True,
        num_rows="dynamic"
    )
    
    # Detectar mudanças
    if detectar_mudancas_dataframe(df_editado, st.session_state.hash_anterior_ativos, "Inventário de Ativos"):
        st.warning("⚠️ Alterações detectadas e registradas na auditoria!")
    
    st.session_state.hash_anterior_ativos = gerar_hash_dataframe(df_editado)
    st.session_state.dados_ativos = df_editado
    
    # Resumo visual
    st.markdown("---")
    st.markdown("<h4 style='color: #00D1FF;'>📊 Análise Visual</h4>", unsafe_allow_html=True)
    
    col_grafico1, col_grafico2 = st.columns(2)
    
    with col_grafico1:
        st.markdown("**Status dos Equipamentos**")
        status_count = st.session_state.dados_ativos["Status"].value_counts()
        st.bar_chart(status_count)
    
    with col_grafico2:
        st.markdown("**Distribuição por Categoria**")
        cat_count = st.session_state.dados_ativos["Categoria"].value_counts()
        st.bar_chart(cat_count)

# --- ABA 2: OPORTUNIDADES (VENDAS) ---
with tab2:
    st.markdown("<h3 style='color: #00D1FF;'>💡 Detecção de Oportunidades de Venda</h3>", unsafe_allow_html=True)
    
    itens_criticos = verificar_itens_vencidos(st.session_state.dados_ativos)
    
    if len(itens_criticos) > 0:
        st.markdown("""
        <div class="alert-vencido">
            <b>🚨 ALERTA CRÍTICO!</b><br>
            Foram detectados equipamentos com inspeção vencida. Ação imediata recomendada.
        </div>
        """, unsafe_allow_html=True)
        
        for item in itens_criticos:
            col_item, col_acao = st.columns([3, 1])
            
            with col_item:
                st.markdown(f"""
                <div class="alert-vencido">
                    <b>Tag:</b> {item['tag']}<br>
                    <b>Tipo:</b> {item['tipo']}<br>
                    <b>Dias vencidos:</b> <span style='color: #FF6B6B;'>{-item['dias_vencidos']} dias</span><br>
                    <b>Próxima Externa:</b> {item['proxima_ext'].strftime('%d/%m/%Y')}<br>
                    <b>Próxima Interna:</b> {item['proxima_int'].strftime('%d/%m/%Y')}
                </div>
                """, unsafe_allow_html=True)
            
            with col_acao:
                mensagem_alerta = f"""Olá Felipe, o sistema detectou que a empresa {st.session_state.config_cliente['empresa']} possui o ativo {item['tag']} vencido desde {-item['dias_vencidos']} dias. Solicito orçamento para regularização da inspeção."""
                
                link_wa = gerar_link_whatsapp(st.session_state.config_cliente["whatsapp"], mensagem_alerta)
                
                st.markdown(f"""
                <a href="{link_wa}" target="_blank">
                    <button style="
                        background-color: #00D1FF;
                        color: #000;
                        padding: 8px 12px;
                        border: none;
                        border-radius: 6px;
                        cursor: pointer;
                        font-weight: 700;
                        width: 100%;
                    ">💬 Enviar WhatsApp</button>
                </a>
                """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="alert-ok">
            <b>✅ Tudo em Dia!</b><br>
            Nenhum equipamento vencido foi detectado no sistema.
        </div>
        """, unsafe_allow_html=True)
    
    st.divider()
    st.markdown("<h4 style='color: #00D1FF;'>📈 Análise de Risco</h4>", unsafe_allow_html=True)
    
    # Gráfico de vencimentos próximos
    dias_vencimento = []
    tags = []
    
    for idx, row in st.session_state.dados_ativos.iterrows():
        dias = calcular_dias_vencimento(row["Data Próxima Externa"])
        dias_vencimento.append(dias)
        tags.append(row["Tag"])
    
    df_risco = pd.DataFrame({
        "Tag": tags,
        "Dias para Vencimento": dias_vencimento
    }).sort_values("Dias para Vencimento")
    
    st.bar_chart(df_risco.set_index("Tag"))

# --- ABA 3: INSTRUMENTOS ---
with tab3:
    st.markdown("<h3 style='color: #00D1FF;'>🌡️ Calibração de Instrumentos</h3>", unsafe_allow_html=True)
    
    column_config_inst = {
        "ID": st.column_config.TextColumn("ID", width="small"),
        "Tipo": st.column_config.SelectboxColumn(
            "Tipo",
            options=["Manômetro", "Válvula de Segurança", "Termômetro", "Outro"],
            width="medium"
        ),
        "Modelo": st.column_config.TextColumn("Modelo", width="medium"),
        "Data Calibração": st.column_config.DateColumn("Última Calibração"),
        "Status": st.column_config.SelectboxColumn(
            "Status",
            options=["Ativo", "Vencido", "Em Manutenção"],
            width="small"
        )
    }
    
    df_instrumentos_editado = st.data_editor(
        st.session_state.dados_instrumentos,
        column_config=column_config_inst,
        use_container_width=True,
        num_rows="dynamic"
    )
    
    detectar_mudancas_dataframe(df_instrumentos_editado, st.session_state.hash_anterior_instrumentos, "Instrumentos")
    st.session_state.hash_anterior_instrumentos = gerar_hash_dataframe(df_instrumentos_editado)
    st.session_state.dados_instrumentos = df_instrumentos_editado

# --- ABA 4: AUDITORIA & HISTÓRICO ---
with tab4:
    st.markdown("<h3 style='color: #00D1FF;'>📜 Histórico de Auditoria</h3>", unsafe_allow_html=True)
    
    if len(st.session_state.historico_auditoria) > 0:
        df_auditoria = pd.DataFrame(st.session_state.historico_auditoria)
        st.dataframe(df_auditoria, use_container_width=True)
        
        # Botão para exportar auditoria
        csv_auditoria = df_auditoria.to_csv(index=False, encoding='utf-8')
        st.download_button(
            label="📥 Baixar Relatório de Auditoria",
            data=csv_auditoria,
            file_name=f"auditoria_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
            mime="text/csv"
        )
    else:
        st.info("ℹ️ Nenhum evento de auditoria registrado ainda.")

# --- ABA 5: EXPORTAR DADOS ---
with tab5:
    st.markdown("<h3 style='color: #00D1FF;'>☁️ Exportar Dados</h3>", unsafe_allow_html=True)
    
    col_exp1, col_exp2 = st.columns(2)
    
    with col_exp1:
        st.markdown("**Exportar Ativos**")
        csv_ativos = st.session_state.dados_ativos.to_csv(index=False, encoding='utf-8')
        st.download_button(
            label="📥 Baixar CSV - Ativos",
            data=csv_ativos,
            file_name=f"ativos_{datetime.now().strftime('%Y%m%d')}.csv",
            mime="text/csv"
        )
    
    with col_exp2:
        st.markdown("**Exportar Instrumentos**")
        csv_inst = st.session_state.dados_instrumentos.to_csv(index=False, encoding='utf-8')
        st.download_button(
            label="📥 Baixar CSV - Instrumentos",
            data=csv_inst,
            file_name=f"instrumentos_{datetime.now().strftime('%Y%m%d')}.csv",
            mime="text/csv"
        )
    
    st.divider()
    
    st.markdown("**Relatório Consolidado (JSON)**")
    relatorio_json = {
        "empresa": st.session_state.config_cliente["empresa"],
        "data_exportacao": datetime.now().isoformat(),
        "ativos": st.session_state.dados_ativos.to_dict(orient='records'),
        "instrumentos": st.session_state.dados_instrumentos.to_dict(orient='records'),
        "auditoria": st.session_state.historico_auditoria
    }
    
    json_str = json.dumps(relatorio_json, indent=2, ensure_ascii=False, default=str)
    st.download_button(
        label="📥 Baixar JSON - Relatório Completo",
        data=json_str,
        file_name=f"relatorio_completo_{datetime.now().strftime('%Y%m%d')}.json",
        mime="application/json"
    )

# ============================================================================
# RODAPÉ
# ============================================================================

st.divider()
st.markdown("""
    <div style='text-align: center; color: #999; font-size: 12px; margin-top: 20px;'>
        <p>
            Sistema de Gestão de Ativos NR 13 | 
            <a href="https://wa.me/5581997538656" target="_blank" style="color: #00D1FF;">Suporte WhatsApp</a> |
            <a href="mailto:eng.alvescs@gmail.com" style="color: #00D1FF;">Email</a>
        </p>
        <p style='color: #666;'>
            © 2026 Felipe Alves Consultoria e Serviços - Todos os direitos reservados
        </p>
    </div>
""", unsafe_allow_html=True)
