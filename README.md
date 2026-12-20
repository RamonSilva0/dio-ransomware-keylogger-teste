# dio-ransomware-keylogger-teste]

Este projeto foi desenvolvido como parte dos estudos de **Cibersegurança**, com o objetivo de compreender conceitos relacionados à criptografia de arquivos, descriptografia e funcionamento de técnicas utilizadas em ameaças digitais.

O laboratório utiliza arquivos fictícios e um ambiente controlado para fins exclusivamente educacionais.

## 🎯 Objetivos

- Compreender conceitos básicos de criptografia e descriptografia.
- Conhecer a biblioteca `Fernet`, da biblioteca `cryptography`.
- Estudar o funcionamento de técnicas associadas a ransomware.
- Compreender os riscos relacionados à captura de informações.
- 
## 🛠️ Tecnologias utilizadas

- **Python 3**
- **Cryptography (Fernet)**
- **Pynput** (conforme implementação do laboratório)
- **SMTP** para demonstração de envio de e-mails.
- **Visual Studio Code**
- **Git e GitHub**

## 📁 Estrutura do projeto

```text
malware-teste/
│
├── keylogger/
│   ├── keylogger.pyw
│   ├── keylogger_email.py
│   └── .gitignore
│
├── test_files/
│   ├── dados_confidencias
│   └── senhas.txt
│
├── .gitignore
├── ransomware-teste.py
├── descriptografar.py
└── LEIA ISSO.txt
```

Módulo de Ransomware

O módulo de ransomware foi desenvolvido para estudar conceitos de criptografia e descriptografia de arquivos utilizando a biblioteca Fernet.

As atividades envolvem:

Geração e armazenamento de chave criptográfica.

Carregamento da chave.

Criptografia de arquivos de teste.

Descriptografia utilizando a chave correspondente.

Os arquivos presentes na pasta test_files são fictícios e destinados exclusivamente aos testes do laboratório.

⌨️ Módulo de Keylogger

O módulo de Keylogger faz parte dos estudos sobre captura de informações e riscos relacionados a esse tipo de ameaça.

O projeto também contempla uma demonstração de envio de e-mail utilizando SMTP, com o objetivo de compreender conceitos de comunicação entre aplicações.

📧 Teste de envio de e-mail

Foi realizado um teste de comunicação utilizando SMTP para compreender o processo de envio de mensagens por meio de uma conta de e-mail.

As credenciais devem ser fornecidas durante a execução, nunca armazenadas diretamente no código ou publicadas no repositório.

⚠️ Aviso de segurança

Este projeto possui finalidade exclusivamente educacional e foi desenvolvido para estudos em ambiente controlado.

Utilize somente arquivos fictícios e autorizados.

Não execute os experimentos em computadores ou arquivos de terceiros.

Não utilize credenciais reais nos arquivos de teste.

Chaves criptográficas, senhas e registros locais não devem ser publicados.

O repositório não deve ser utilizado para atividades maliciosas.

📚 Aprendizados

Durante o desenvolvimento deste laboratório, foram praticados conceitos de:

Criptografia simétrica.

Geração e utilização de chaves criptográficas.

Comunicação SMTP.

Noções de segurança da informação.

Projeto desenvolvido para fins de estudo e aprendizado em Cibersegurança.
