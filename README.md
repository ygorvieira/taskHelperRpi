# 📝 taskHelperRpi

Um gerenciador de tarefas leve, rápido e interativo executado diretamente no terminal. Este projeto foi especialmente desenvolvido para rodar de forma otimizada em ambientes embarcados e de baixo consumo, como o **Raspberry Pi 3** utilizando o sistema operacional ultraleve **Alpine Linux**.

---

## 🚀 Funcionalidades

- **Gerenciamento Completo de Tarefas (CLI)**:
  - Listagem clara de todas as tarefas com indicadores visuais de status.
  - Criação de novas tarefas com ou sem prazo definido.
  - Edição de nomes e prazos de tarefas existentes.
  - Conclusão rápida e opção para adiar prazos em múltiplos dias.
- **Persistência Leve**: Os dados são salvos localmente no arquivo `tarefas.json`, garantindo que não haja consumo desnecessário de memória ou necessidade de um banco de dados robusto.
- **Zero Dependências Externas**: Utiliza apenas a biblioteca padrão do Python, mantendo o consumo de recursos extremamente baixo — ideal para o Alpine Linux.

---

## 🛠️ Requisitos de Sistema

- **Dispositivo**: Raspberry Pi 3 (ou qualquer computador de placa única similar).
- **Sistema Operacional**: Alpine Linux (focado em segurança, simplicidade e eficiência de recursos).
- **Interpretador**: Python 3.x.

---

## 📦 Instalação e Preparação no Alpine Linux

Como o Alpine Linux é extremamente enxuto por padrão, você precisará preparar o ambiente básico do Python. Siga os passos abaixo conectando-se via SSH ou diretamente no terminal do Raspberry Pi:

### 1. Atualizar os Repositórios e Instalar o Python 3
Execute os comandos abaixo com privilégios de superusuário (`root` ou utilizando `sudo`):

```bash
# Atualiza os índices de pacotes do Alpine
apk update

# Instala o interpretador do Python 3
apk add python3
```

### 2. Obter o Código do Projeto
Você pode clonar este repositório caso tenha o `git` instalado (`apk add git`), ou copiar o arquivo `app.py` diretamente para o seu diretório de preferência no Raspberry Pi:

```bash
# Navegue até a pasta de sua escolha
mkdir -p ~/taskHelperRpi
cd ~/taskHelperRpi
# (Cole ou transfira o app.py para cá)
```

### 3. Ajustar Permissões de Execução
Para poder rodar o script diretamente como um comando, dê permissão de execução ao arquivo:

```bash
chmod +x app.py
```

---

## 🚦 Como Utilizar

Para iniciar o gerenciador de tarefas, execute o comando correspondente na pasta do projeto:

```bash
python3 app.py
```

Ou, caso tenha dado a permissão de execução:

```bash
./app.py
```

### 🎮 Opções do Menu Interativo:
Ao iniciar o programa, você terá acesso ao menu numerado:
- **`1`** - Listar todas as tarefas (exibe o status `[ ]` para pendente e `[X]` para concluída, além do prazo se houver).
- **`2`** - Criar Nova tarefa (solicita o nome e opcionalmente a data limite no formato `AAAA-MM-DD`).
- **`3`** - Editar tarefa (permite alterar o nome ou prazo de uma tarefa existente pelo seu índice).
- **`4`** - Concluir tarefa (marca uma tarefa como concluída utilizando o seu índice).
- **`5`** - Adiar tarefa (soma um número de dias ao prazo de uma tarefa).
- **`0`** - Sair (encerra o utilitário de forma segura).

---

## 💡 Dica de Produtividade: Criando um Atalho (Alias)

No Alpine Linux, o interpretador padrão de comandos costuma ser o `ash` (ou `bash` caso você o tenha instalado). Para abrir o seu gerenciador de tarefas de qualquer lugar do terminal digitando apenas `tarefas`, configure um atalho:

### Para o Shell padrão (ash / sh) ou Bash:
1. Abra o arquivo de perfil do seu usuário:
   ```bash
   nano ~/.profile
   ```
2. Adicione a seguinte linha ao final do arquivo (substituindo pelo caminho absoluto de onde salvou o script):
   ```bash
   alias tarefas="python3 /home/ygor/taskHelperRpi/app.py"
   ```
3. Salve o arquivo (`Ctrl+O`, `Enter`, `Ctrl+X`) e recarregue as configurações:
   ```bash
   source ~/.profile
   ```

Agora, basta digitar `tarefas` no terminal para gerenciar o seu dia a dia!

---

## 💾 Estrutura dos Dados (`tarefas.json`)

As informações são gravadas localmente em um arquivo estruturado da seguinte forma:

```json
[
    {
        "nome": "Comprar insumos para o Raspberry Pi",
        "completa": false,
        "possui_prazo": true,
        "prazo": "2026-05-25"
    },
    {
        "nome": "Configurar backup automático do Alpine OS",
        "completa": true,
        "possui_prazo": false,
        "prazo": null
    }
]
```

---

## 🛡️ Licença e Contribuição

Sinta-se à vontade para expandir as funcionalidades do seu **taskHelperRpi**! Se você quiser adicionar notificações no terminal, integrações com cronjobs ou displays físicos no seu Raspberry Pi, o código padrão em Python puro torna tudo muito acessível.

Desenvolvido com foco em eficiência e minimalismo. 🖥️⚡
