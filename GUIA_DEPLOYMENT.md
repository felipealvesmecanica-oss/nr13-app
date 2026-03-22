# 🚀 GUIA DE DEPLOYMENT

## ⚡ OPÇÃO 1: Executar Localmente (Recomendado para Testes)

### Windows
```bash
# 1. Abra PowerShell ou CMD
# 2. Navegue até a pasta do projeto
cd C:\caminho\para\app

# 3. Instale dependências
pip install -r requirements.txt

# 4. Execute
streamlit run app_nr13_completo.py
```

### macOS / Linux
```bash
# 1. Abra terminal
# 2. Navegue até a pasta
cd ~/caminho/para/app

# 3. Instale dependências
pip install -r requirements.txt

# 4. Execute
streamlit run app_nr13_completo.py
```

A app abrirá em: **http://localhost:8501**

---

## ☁️ OPÇÃO 2: Deployment Gratuito em Streamlit Cloud

### Passo 1: Prepare o GitHub
```bash
# Crie um repositório GitHub
# Suba os arquivos:
# - app_nr13_completo.py
# - requirements.txt
```

### Passo 2: Deploy
1. Acesse: https://streamlit.io/cloud
2. Clique em "Create app"
3. Conecte seu repositório GitHub
4. Selecione:
   - Repository: seu-repo
   - Branch: main
   - File name: app_nr13_completo.py
5. Clique em "Deploy"

**Vantagens:**
- ✅ Gratuito
- ✅ HTTPS automático
- ✅ URL pública
- ✅ Deploy em 1 minuto

**Desvantagens:**
- ❌ Dados não persistem (reinicializam ao recarregar)
- ❌ Limite de CPU/Memória

---

## 🐳 OPÇÃO 3: Docker (Para Servidores)

### Passo 1: Crie Dockerfile

```dockerfile
FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY app_nr13_completo.py .

EXPOSE 8501

CMD ["streamlit", "run", "app_nr13_completo.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

### Passo 2: Build e Execute
```bash
# Build
docker build -t nr13-app .

# Run
docker run -p 8501:8501 nr13-app
```

**Acesse**: http://localhost:8501

---

## 🖥️ OPÇÃO 4: Servidor Linux com Nginx

### Passo 1: Instale Dependências
```bash
sudo apt update
sudo apt install python3-pip python3-venv

# Clone/copie seu projeto
cd /var/www/nr13-app
```

### Passo 2: Crie Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Passo 3: Configure Nginx como Proxy
```nginx
# /etc/nginx/sites-available/nr13
upstream streamlit {
    server 127.0.0.1:8501;
}

server {
    listen 80;
    server_name seu-dominio.com.br;

    location / {
        proxy_pass http://streamlit;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### Passo 4: Inicie o Serviço
```bash
# Enable site
sudo ln -s /etc/nginx/sites-available/nr13 /etc/nginx/sites-enabled/

# Teste config
sudo nginx -t

# Reinicie
sudo systemctl restart nginx

# Inicie Streamlit (em background)
nohup streamlit run app_nr13_completo.py --server.port=8501 > streamlit.log 2>&1 &
```

---

## 🔒 SEGURANÇA PARA PRODUÇÃO

### 1. Autenticação (Proteja com Senha)

Crie arquivo `authentication.py`:
```python
import streamlit as st

def check_password():
    """Retorna True se a senha está correta."""
    if "password_correct" not in st.session_state:
        st.session_state.password_correct = False

    if not st.session_state.password_correct:
        # Sidebar para login
        with st.sidebar:
            st.markdown("### 🔐 Login")
            password = st.text_input("Senha:", type="password")
            if st.button("Entrar"):
                if password == "SUA_SENHA_AQUI":  # ALTERE!
                    st.session_state.password_correct = True
                    st.rerun()
                else:
                    st.error("Senha incorreta")
                    return False
        return False
    return True
```

No início de `app_nr13_completo.py`:
```python
from authentication import check_password

if not check_password():
    st.stop()

# Rest of the app...
```

### 2. Esconda Dados Sensíveis
```python
import os
from dotenv import load_dotenv

load_dotenv()

WHATSAPP_NUMBER = os.getenv("WHATSAPP_NUMBER", "+5581997538656")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD")
```

Crie `.env`:
```
WHATSAPP_NUMBER=+5581997538656
ADMIN_PASSWORD=sua_senha_segura
```

### 3. HTTPS (SSL/TLS)
Recomendado usar Let's Encrypt:
```bash
sudo apt install certbot python3-certbot-nginx
sudo certbot --nginx -d seu-dominio.com.br
```

---

## 💾 PERSISTÊNCIA DE DADOS

### Salvar em CSV (Simples)
```python
# Ao final de cada edição
st.session_state.dados_ativos.to_csv('ativos_backup.csv', index=False)
st.session_state.dados_instrumentos.to_csv('instrumentos_backup.csv', index=False)
```

### Salvar em SQLite (Robusto)
```python
import sqlite3

def salvar_ativos():
    conn = sqlite3.connect('nr13.db')
    st.session_state.dados_ativos.to_sql('ativos', conn, if_exists='replace')
    conn.close()
```

### Salvar em Nuvem (AWS S3, Google Cloud)
```python
import boto3

s3 = boto3.client('s3')
s3.put_object(
    Bucket='seu-bucket',
    Key='ativos.csv',
    Body=st.session_state.dados_ativos.to_csv(index=False)
)
```

---

## 📊 MONITORAMENTO

### Logs
```bash
# Ver logs em tempo real
tail -f streamlit.log

# Salvar logs com data
streamlit run app_nr13_completo.py >> logs/$(date +%Y%m%d).log 2>&1
```

### Uptime (PM2)
```bash
npm install -g pm2

pm2 start "streamlit run app_nr13_completo.py --server.port=8501" --name "nr13"
pm2 save
pm2 startup
```

---

## 🔄 ATUALIZAÇÕES

### Atualizar Código
```bash
cd /var/www/nr13-app
git pull origin main

# Se adicionar dependências
pip install -r requirements.txt

# Reinicie
pm2 restart nr13
```

---

## 🆘 TROUBLESHOOTING DEPLOYMENT

### App não abre
```bash
# Verifique se está rodando
lsof -i :8501

# Veja logs
tail -100 streamlit.log
```

### Erro de memória
```bash
# Verifique uso
free -h

# Aumente swap se necessário
sudo dd if=/dev/zero of=/swapfile bs=1G count=2
sudo chmod 600 /swapfile
sudo mkswap /swapfile
sudo swapon /swapfile
```

### Timeout (30 segundos)
Configure no `app_nr13_completo.py`:
```python
st.set_page_config(
    page_title="...",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Aumente timeout
import streamlit as st
st.set_option('client.toolbarMode', 'viewer')  # Remove toolbar se pesado
```

---

## ✅ CHECKLIST DEPLOYMENT

- [ ] Dependências instaladas
- [ ] App executa localmente sem erros
- [ ] Banco de dados/persistência configurado
- [ ] HTTPS ativo (produção)
- [ ] Autenticação implementada
- [ ] Logs configurados
- [ ] Backup automático ativo
- [ ] Monitoramento em tempo real
- [ ] Testes de carga OK
- [ ] Documentação atualizada
- [ ] Time treinado
- [ ] Suporte definido

---

## 📞 SUPORTE PÓS-DEPLOYMENT

**Felipe Alves Consultoria e Serviços**
- 📱 WhatsApp: (81) 99753-8656
- 📧 Email: eng.alvescs@gmail.com
- Disponível para consultoria de deploy e troubleshooting

---

**Recomendação**: Para produção, use Streamlit Cloud ou Docker com persistência em banco de dados!
