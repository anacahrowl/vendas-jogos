"""
Dashboard Profissional de Análise de Vendas de Jogos
Design: Vaporwave Theme
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

# Configuração da página
st.set_page_config(
    page_title="Gaming Analytics Dashboard",
    page_icon="▶",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Paleta de cores Vaporwave
VAPORWAVE_COLORS = {
    'primary': '#B967FF',      # Roxo
    'secondary': '#05D9E8',    # Ciano/Azul
    'accent': '#FF6AC1',       # Rosa
    'dark': '#0A0E27',         # Quase preto
    'background': '#1A1D3F',   # Azul escuro
    'surface': '#252947',      # Cinza azulado
    'text': '#E8E9F3',         # Branco suave
    'grid': '#2D3250'          # Grid lines
}

# CSS Customizado - Tema Vaporwave
st.markdown(f"""
    <style>
    /* Importar fonte moderna */
    @import url('https://fonts.googleapis.com/css2?family=Rajdhani:wght@300;400;500;600;700&display=swap');
    
    /* Configuração global */
    * {{
        font-family: 'Rajdhani', sans-serif;
    }}
    
    /* Background principal */
    .main {{
        background: linear-gradient(135deg, {VAPORWAVE_COLORS['dark']} 0%, {VAPORWAVE_COLORS['background']} 100%);
        padding: 2rem 1rem;
    }}
    
    /* Sidebar */
    [data-testid="stSidebar"] {{
        background: linear-gradient(180deg, {VAPORWAVE_COLORS['surface']} 0%, {VAPORWAVE_COLORS['dark']} 100%);
        border-right: 2px solid {VAPORWAVE_COLORS['primary']};
    }}
    
    [data-testid="stSidebar"] .css-1d391kg {{
        color: {VAPORWAVE_COLORS['text']};
    }}
    
    /* Títulos */
    h1, h2, h3 {{
        color: {VAPORWAVE_COLORS['primary']};
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 2px;
        text-shadow: 0 0 20px {VAPORWAVE_COLORS['primary']}80;
    }}
    
    /* Métricas */
    [data-testid="stMetricValue"] {{
        color: {VAPORWAVE_COLORS['secondary']};
        font-size: 2.5rem;
        font-weight: 700;
        text-shadow: 0 0 15px {VAPORWAVE_COLORS['secondary']}60;
    }}
    
    [data-testid="stMetricLabel"] {{
        color: {VAPORWAVE_COLORS['text']};
        font-size: 0.9rem;
        text-transform: uppercase;
        letter-spacing: 1px;
        font-weight: 500;
    }}
    
    .stMetric {{
        background: linear-gradient(135deg, {VAPORWAVE_COLORS['surface']} 0%, {VAPORWAVE_COLORS['dark']} 100%);
        padding: 1.5rem;
        border-radius: 15px;
        border: 1px solid {VAPORWAVE_COLORS['primary']}40;
        box-shadow: 0 8px 32px 0 rgba(185, 103, 255, 0.2);
        backdrop-filter: blur(4px);
    }}
    
    /* Cards e containers */
    .element-container {{
        color: {VAPORWAVE_COLORS['text']};
    }}
    
    /* Divisores */
    hr {{
        border: none;
        height: 2px;
        background: linear-gradient(90deg, 
            transparent 0%, 
            {VAPORWAVE_COLORS['primary']} 20%, 
            {VAPORWAVE_COLORS['secondary']} 50%, 
            {VAPORWAVE_COLORS['accent']} 80%, 
            transparent 100%);
        margin: 2rem 0;
        box-shadow: 0 0 20px {VAPORWAVE_COLORS['primary']}60;
    }}
    
    /* Botões de rádio */
    .stRadio > label {{
        color: {VAPORWAVE_COLORS['text']};
        font-weight: 500;
        font-size: 1.1rem;
    }}
    
    /* SelectBox e outros inputs */
    .stSelectbox label, .stMultiSelect label {{
        color: {VAPORWAVE_COLORS['text']};
        font-weight: 500;
    }}
    
    /* DataFrame */
    .dataframe {{
        background-color: {VAPORWAVE_COLORS['surface']}40 !important;
        color: {VAPORWAVE_COLORS['text']} !important;
    }}
    
    /* Scrollbar customizada */
    ::-webkit-scrollbar {{
        width: 10px;
        height: 10px;
    }}
    
    ::-webkit-scrollbar-track {{
        background: {VAPORWAVE_COLORS['dark']};
    }}
    
    ::-webkit-scrollbar-thumb {{
        background: linear-gradient(180deg, {VAPORWAVE_COLORS['primary']}, {VAPORWAVE_COLORS['secondary']});
        border-radius: 10px;
    }}
    
    ::-webkit-scrollbar-thumb:hover {{
        background: {VAPORWAVE_COLORS['accent']};
    }}
    
    /* Texto geral */
    p, span, div {{
        color: {VAPORWAVE_COLORS['text']};
    }}
    
    /* Info boxes */
    .stAlert {{
        background-color: {VAPORWAVE_COLORS['surface']};
        border-left: 4px solid {VAPORWAVE_COLORS['secondary']};
        color: {VAPORWAVE_COLORS['text']};
    }}
    </style>
    """, unsafe_allow_html=True)


@st.cache_data
def carregar_dados():
    """Carrega e cacheia os dados"""
    try:
        df_kaggle = pd.read_csv('data/processed/kaggle_limpo.csv')
        df_api = pd.read_csv('data/processed/api_limpo.csv')
        return df_kaggle, df_api, True
    except FileNotFoundError:
        return None, None, False

def criar_layout_plotly():
    """Template de layout para gráficos Plotly com tema Vaporwave"""
    return dict(
        plot_bgcolor=VAPORWAVE_COLORS['dark'],
        paper_bgcolor=VAPORWAVE_COLORS['dark'],
        font=dict(
            family='Rajdhani, sans-serif',
            color=VAPORWAVE_COLORS['text'],
            size=12
        ),
        title_font=dict(
            size=18,
            color=VAPORWAVE_COLORS['primary']
        ),
        xaxis=dict(
            gridcolor=VAPORWAVE_COLORS['grid'],
            color=VAPORWAVE_COLORS['text'],
            showgrid=True
        ),
        yaxis=dict(
            gridcolor=VAPORWAVE_COLORS['grid'],
            color=VAPORWAVE_COLORS['text'],
            showgrid=True
        ),
        hovermode='x unified'
    )

def pagina_principal():
    """Página inicial do dashboard"""
    st.markdown(f"""
        <h1 style='text-align: center; font-size: 3rem; margin-bottom: 0;'>
            GAMING ANALYTICS
        </h1>
        <p style='text-align: center; color: {VAPORWAVE_COLORS['secondary']}; 
           font-size: 1.2rem; margin-top: 0; letter-spacing: 3px;'>
            DATA-DRIVEN INSIGHTS
        </p>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Carrega dados
    df_kaggle, df_api, sucesso = carregar_dados()
    
    if not sucesso:
        st.error("⚠ Dados não encontrados. Execute os scripts de coleta e limpeza primeiro.")
        st.stop()
    
    # Métricas principais
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            "Total de Jogos", 
            f"{len(df_kaggle):,}",
            help="Número total de jogos no dataset"
        )
    
    with col2:
        st.metric(
            "Vendas Globais", 
            f"{df_kaggle['Global_Sales'].sum():.0f}M",
            help="Total de vendas em milhões de cópias"
        )
    
    with col3:
        st.metric(
            "Plataformas", 
            f"{df_kaggle['Platform'].nunique()}",
            help="Número de plataformas diferentes"
        )
    
    with col4:
        st.metric(
            "Gêneros", 
            f"{df_kaggle['Genre'].nunique()}",
            help="Número de gêneros diferentes"
        )
    
    st.markdown("---")
    
    # Gráficos principais
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Top 10 Plataformas")
        vendas_plataforma = df_kaggle.groupby('Platform')['Global_Sales'].sum().sort_values(ascending=False).head(10)
        
        fig = go.Figure(data=[
            go.Bar(
                y=vendas_plataforma.index,
                x=vendas_plataforma.values,
                orientation='h',
                marker=dict(
                    color=vendas_plataforma.values,
                    colorscale=[[0, VAPORWAVE_COLORS['primary']], 
                               [0.5, VAPORWAVE_COLORS['secondary']], 
                               [1, VAPORWAVE_COLORS['accent']]],
                    line=dict(color=VAPORWAVE_COLORS['primary'], width=1)
                ),
                hovertemplate='<b>%{y}</b><br>Vendas: %{x:.2f}M<extra></extra>'
            )
        ])
        fig.update_layout(**criar_layout_plotly(), height=400, showlegend=False)
        fig.update_xaxes(title_text="Vendas (milhões)")
        fig.update_yaxes(title_text="Plataforma", categoryorder='total ascending')
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("Distribuição por Gênero")
        vendas_genero = df_kaggle.groupby('Genre')['Global_Sales'].sum().sort_values(ascending=False)
        
        fig = go.Figure(data=[
            go.Pie(
                labels=vendas_genero.index,
                values=vendas_genero.values,
                hole=0.5,
                marker=dict(
                    colors=[VAPORWAVE_COLORS['primary'], VAPORWAVE_COLORS['secondary'], 
                           VAPORWAVE_COLORS['accent'], VAPORWAVE_COLORS['primary'] + '80',
                           VAPORWAVE_COLORS['secondary'] + '80', VAPORWAVE_COLORS['accent'] + '80'] * 3,
                    line=dict(color=VAPORWAVE_COLORS['dark'], width=2)
                ),
                hovertemplate='<b>%{label}</b><br>Vendas: %{value:.2f}M<br>%{percent}<extra></extra>'
            )
        ])
        fig.update_layout(**criar_layout_plotly(), height=400, showlegend=True)
        st.plotly_chart(fig, use_container_width=True)
    
    # Evolução temporal
    st.subheader("Evolução das Vendas ao Longo do Tempo")
    vendas_ano = df_kaggle.groupby('Year')['Global_Sales'].sum().reset_index()
    
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=vendas_ano['Year'],
        y=vendas_ano['Global_Sales'],
        mode='lines+markers',
        line=dict(color=VAPORWAVE_COLORS['secondary'], width=3),
        marker=dict(
            size=8,
            color=VAPORWAVE_COLORS['accent'],
            line=dict(color=VAPORWAVE_COLORS['primary'], width=2)
        ),
        fill='tozeroy',
        fillcolor='rgba(5, 217, 232, 0.12)',
        hovertemplate='<b>Ano %{x}</b><br>Vendas: %{y:.2f}M<extra></extra>'
    ))
    fig.update_layout(**criar_layout_plotly(), height=400)
    fig.update_xaxes(title_text="Ano")
    fig.update_yaxes(title_text="Vendas (milhões)")
    st.plotly_chart(fig, use_container_width=True)


def pagina_top_jogos():
    """Página com ranking de jogos"""
    st.markdown(f"""
        <h1 style='text-align: center;'>TOP GAMES RANKING</h1>
    """, unsafe_allow_html=True)
    st.markdown("---")
    
    df_kaggle, _, sucesso = carregar_dados()
    if not sucesso:
        st.error("Dados não encontrados")
        st.stop()
    
    # Filtros
    col1, col2, col3 = st.columns(3)
    
    with col1:
        quantidade = st.selectbox("Mostrar top:", [10, 20, 50, 100], index=1)
    
    with col2:
        plataformas = ['Todas'] + sorted(df_kaggle['Platform'].unique().tolist())
        plataforma_selecionada = st.selectbox("Plataforma:", plataformas)
    
    with col3:
        generos = ['Todos'] + sorted(df_kaggle['Genre'].unique().tolist())
        genero_selecionado = st.selectbox("Gênero:", generos)
    
    # Aplica filtros
    df_filtrado = df_kaggle.copy()
    
    if plataforma_selecionada != 'Todas':
        df_filtrado = df_filtrado[df_filtrado['Platform'] == plataforma_selecionada]
    
    if genero_selecionado != 'Todos':
        df_filtrado = df_filtrado[df_filtrado['Genre'] == genero_selecionado]
    
    # Top jogos
    top_jogos = df_filtrado.nlargest(quantidade, 'Global_Sales')[
        ['Name', 'Platform', 'Year', 'Genre', 'Global_Sales']
    ].reset_index(drop=True)
    
    top_jogos.index = top_jogos.index + 1
    
    st.subheader(f"Top {quantidade} Jogos")
    
    # Gráfico
    top_display = top_jogos.head(20)
    fig = go.Figure(data=[
        go.Bar(
            y=top_display['Name'],
            x=top_display['Global_Sales'],
            orientation='h',
            marker=dict(
                color=top_display['Global_Sales'],
                colorscale=[[0, VAPORWAVE_COLORS['primary']], 
                           [0.5, VAPORWAVE_COLORS['secondary']], 
                           [1, VAPORWAVE_COLORS['accent']]],
                line=dict(color=VAPORWAVE_COLORS['primary'], width=1)
            ),
            hovertemplate='<b>%{y}</b><br>Vendas: %{x:.2f}M<br>' + 
                         'Plataforma: ' + top_display['Platform'].astype(str) + 
                         '<br>Ano: ' + top_display['Year'].astype(str) + '<extra></extra>'
        )
    ])
    layout = criar_layout_plotly()
    layout.update(height=600, showlegend=False)
    fig.update_layout(**layout)
    fig.update_xaxes(title_text="Vendas (milhões)")
    fig.update_yaxes(title_text="", categoryorder='total ascending')
    st.plotly_chart(fig, use_container_width=True)
    
    # Tabela
    st.subheader("Tabela Completa")
    st.dataframe(
        top_jogos.rename(columns={
            'Name': 'Jogo',
            'Platform': 'Plataforma',
            'Year': 'Ano',
            'Genre': 'Gênero',
            'Global_Sales': 'Vendas Globais (M)'
        }),
        use_container_width=True,
        height=400
    )


def pagina_analise_regional():
    """Página com análise por região"""
    st.markdown(f"""
        <h1 style='text-align: center;'>REGIONAL ANALYTICS</h1>
    """, unsafe_allow_html=True)
    st.markdown("---")
    
    df_kaggle, _, sucesso = carregar_dados()
    if not sucesso:
        st.error("Dados não encontrados")
        st.stop()
    
    # Vendas por região
    vendas_regionais = {
        'América do Norte': df_kaggle['NA_Sales'].sum(),
        'Europa': df_kaggle['EU_Sales'].sum(),
        'Japão': df_kaggle['JP_Sales'].sum(),
        'Outros': df_kaggle['Other_Sales'].sum()
    }
    
    # Métricas
    col1, col2, col3, col4 = st.columns(4)
    total = sum(vendas_regionais.values())
    
    with col1:
        st.metric("▸ América do Norte", f"{vendas_regionais['América do Norte']:.0f}M",
                 f"{(vendas_regionais['América do Norte']/total*100):.1f}%")
    
    with col2:
        st.metric("▸ Europa", f"{vendas_regionais['Europa']:.0f}M",
                 f"{(vendas_regionais['Europa']/total*100):.1f}%")
    
    with col3:
        st.metric("▸ Japão", f"{vendas_regionais['Japão']:.0f}M",
                 f"{(vendas_regionais['Japão']/total*100):.1f}%")
    
    with col4:
        st.metric("▸ Outros", f"{vendas_regionais['Outros']:.0f}M",
                 f"{(vendas_regionais['Outros']/total*100):.1f}%")
    
    st.markdown("---")
    
    # Gráficos
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Distribuição Regional")
        fig = go.Figure(data=[
            go.Pie(
                labels=list(vendas_regionais.keys()),
                values=list(vendas_regionais.values()),
                hole=0.5,
                marker=dict(
                    colors=[VAPORWAVE_COLORS['primary'], VAPORWAVE_COLORS['secondary'], 
                           VAPORWAVE_COLORS['accent'], VAPORWAVE_COLORS['primary'] + '80'],
                    line=dict(color=VAPORWAVE_COLORS['dark'], width=2)
                ),
                hovertemplate='<b>%{label}</b><br>Vendas: %{value:.2f}M<br>%{percent}<extra></extra>'
            )
        ])
        fig.update_layout(**criar_layout_plotly(), height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("Comparativo Regional")
        fig = go.Figure(data=[
            go.Bar(
                x=list(vendas_regionais.keys()),
                y=list(vendas_regionais.values()),
                marker=dict(
                    color=list(vendas_regionais.values()),
                    colorscale=[[0, VAPORWAVE_COLORS['primary']], 
                               [0.5, VAPORWAVE_COLORS['secondary']], 
                               [1, VAPORWAVE_COLORS['accent']]],
                    line=dict(color=VAPORWAVE_COLORS['primary'], width=1)
                ),
                hovertemplate='<b>%{x}</b><br>Vendas: %{y:.2f}M<extra></extra>'
            )
        ])
        fig.update_layout(**criar_layout_plotly(), height=400, showlegend=False)
        fig.update_xaxes(title_text="Região")
        fig.update_yaxes(title_text="Vendas (milhões)")
        st.plotly_chart(fig, use_container_width=True)
    
    # Análise por gênero e região
    st.subheader("Preferências por Região")
    
    regiao_map = {
        'América do Norte': 'NA_Sales',
        'Europa': 'EU_Sales',
        'Japão': 'JP_Sales',
        'Outros': 'Other_Sales'
    }
    
    regiao_selecionada_nome = st.selectbox(
        "Selecione a região:",
        list(regiao_map.keys())
    )
    
    regiao_selecionada = regiao_map[regiao_selecionada_nome]
    
    vendas_genero_regiao = df_kaggle.groupby('Genre')[regiao_selecionada].sum().sort_values(ascending=False).head(10)
    
    fig = go.Figure(data=[
        go.Bar(
            y=vendas_genero_regiao.index,
            x=vendas_genero_regiao.values,
            orientation='h',
            marker=dict(
                color=vendas_genero_regiao.values,
                colorscale=[[0, VAPORWAVE_COLORS['secondary']], 
                           [0.5, VAPORWAVE_COLORS['primary']], 
                           [1, VAPORWAVE_COLORS['accent']]],
                line=dict(color=VAPORWAVE_COLORS['secondary'], width=1)
            ),
            hovertemplate='<b>%{y}</b><br>Vendas: %{x:.2f}M<extra></extra>'
        )
    ])
    layout = criar_layout_plotly()
    layout.update(height=400, showlegend=False)
    fig.update_layout(**layout)
    fig.update_xaxes(title_text="Vendas (milhões)")
    fig.update_yaxes(title_text="Gênero", categoryorder='total ascending')
    st.plotly_chart(fig, use_container_width=True)


def pagina_api_insights():
    """Página com insights da API"""
    st.markdown(f"""
        <h1 style='text-align: center;'>API INSIGHTS</h1>
        <p style='text-align: center; color: {VAPORWAVE_COLORS['secondary']}; font-size: 1rem;'>
            RAWG DATABASE ANALYTICS
        </p>
    """, unsafe_allow_html=True)
    st.markdown("---")
    
    _, df_api, sucesso = carregar_dados()
    if not sucesso or df_api is None:
        st.error("Dados da API não encontrados")
        st.stop()
    
    # Métricas
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Total de Jogos", f"{len(df_api):,}")
    
    with col2:
        st.metric("Rating Médio", f"{df_api['rating'].mean():.2f}/5.0")
    
    with col3:
        st.metric("Metacritic Médio", f"{df_api['metacritic'].mean():.0f}/100")
    
    st.markdown("---")
    
    # Top jogos por rating
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Top 10 por Rating")
        top_rating = df_api.nlargest(10, 'rating')[['nome', 'rating', 'plataforma']]
        
        fig = go.Figure(data=[
            go.Bar(
                y=top_rating['nome'],
                x=top_rating['rating'],
                orientation='h',
                marker=dict(
                    color=top_rating['rating'],
                    colorscale=[[0, VAPORWAVE_COLORS['accent']], 
                               [0.5, VAPORWAVE_COLORS['primary']], 
                               [1, VAPORWAVE_COLORS['secondary']]],
                    line=dict(color=VAPORWAVE_COLORS['accent'], width=1)
                ),
                hovertemplate='<b>%{y}</b><br>Rating: %{x:.2f}<br>' +
                             'Plataforma: ' + top_rating['plataforma'].astype(str) + '<extra></extra>'
            )
        ])
        layout = criar_layout_plotly()
        layout.update(height=400, showlegend=False)
        fig.update_layout(**layout)
        fig.update_xaxes(title_text="Rating")
        fig.update_yaxes(title_text="", categoryorder='total ascending')
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("Distribuição por Plataforma")
        dist_plataforma = df_api['plataforma'].value_counts()
        
        fig = go.Figure(data=[
            go.Pie(
                labels=dist_plataforma.index,
                values=dist_plataforma.values,
                marker=dict(
                    colors=[VAPORWAVE_COLORS['primary'], VAPORWAVE_COLORS['secondary']],
                    line=dict(color=VAPORWAVE_COLORS['dark'], width=2)
                ),
                hovertemplate='<b>%{label}</b><br>Jogos: %{value}<br>%{percent}<extra></extra>'
            )
        ])
        fig.update_layout(**criar_layout_plotly(), height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    # Distribuição de ratings
    st.subheader("Distribuição de Ratings")
    fig = go.Figure(data=[
        go.Histogram(
            x=df_api['rating'],
            nbinsx=20,
            marker=dict(
                color=VAPORWAVE_COLORS['secondary'],
                line=dict(color=VAPORWAVE_COLORS['primary'], width=1)
            ),
            hovertemplate='Rating: %{x:.1f}<br>Frequência: %{y}<extra></extra>'
        )
    ])
    fig.update_layout(**criar_layout_plotly(), height=400)
    fig.update_xaxes(title_text="Rating")
    fig.update_yaxes(title_text="Frequência")
    st.plotly_chart(fig, use_container_width=True)

def main():
    """Função principal do dashboard"""
    
    # Sidebar com navegação
    st.sidebar.markdown(f"""
        <h2 style='text-align: center; color: {VAPORWAVE_COLORS['primary']}; 
                   text-shadow: 0 0 20px {VAPORWAVE_COLORS['primary']}80;'>
            ▶ NAVIGATION
        </h2>
    """, unsafe_allow_html=True)
    
    st.sidebar.markdown("---")
    
    pagina = st.sidebar.radio(
        "Escolha uma página:",
        ["▸ Dashboard Principal", "▸ Top Games", "▸ Regional Analytics", "▸ API Insights"],
        label_visibility="collapsed"
    )
    
    st.sidebar.markdown("---")
    st.sidebar.markdown(f"""
        <div style='padding: 1rem; background: {VAPORWAVE_COLORS['surface']}40; 
                    border-left: 3px solid {VAPORWAVE_COLORS['secondary']}; border-radius: 5px;'>
            <h3 style='color: {VAPORWAVE_COLORS['secondary']}; margin: 0;'>SOBRE O PROJETO</h3>
            <p style='font-size: 0.9rem; margin-top: 0.5rem;'>
                Dashboard de análise de dados de vendas de videogames com múltiplas fontes.
            </p>
            <p style='font-size: 0.85rem; margin-top: 1rem; color: {VAPORWAVE_COLORS['text']}80;'>
                <strong>Dados:</strong><br>
                • Kaggle: Dataset histórico<br>
                • RAWG API: Dados atuais
            </p>
            <p style='font-size: 0.85rem; margin-top: 1rem; color: {VAPORWAVE_COLORS['text']}80;'>
                <strong>Stack:</strong><br>
                Python • Pandas • Streamlit • Plotly
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    # Renderiza a página selecionada
    if pagina == "▸ Dashboard Principal":
        pagina_principal()
    elif pagina == "▸ Top Games":
        pagina_top_jogos()
    elif pagina == "▸ Regional Analytics":
        pagina_analise_regional()
    elif pagina == "▸ API Insights":
        pagina_api_insights()

if __name__ == "__main__":
    main()
