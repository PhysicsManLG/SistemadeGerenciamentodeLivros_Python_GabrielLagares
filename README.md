Sistema de Gerenciamento de Livros – Python (CLI)
  Autor: Gabriel Lagares
  Versão: 1.0
  Linguagem: Python 3
  Interface: Linha de Comando (CLI)

Sobre o Projeto
O Sistema de Gerenciamento de Livros é um projeto desenvolvido para organizar e controlar uma biblioteca pessoal diretamente pelo terminal.
O programa permite cadastrar, listar, buscar, editar e remover livros, além de registrar se o livro foi lido ou não.
Este projeto foi construído com foco em boas práticas de programação orientada a objetos (POO), organização de código e clareza estrutural — ideal para demonstração técnica em portfólios e entrevistas profissionais.

Funcionalidades
  Adicionar livro: coleta dados via formulário interativo.
  Listar livros: exibe os livros em formato de tabela organizada.
  Buscar livro: pesquisa pelo título e retorna detalhes.
  Editar livro: permite atualizar qualquer campo.
  Remover livro: exclui livros com confirmação.
  Controle de leitura: marca livros como “Lido” ou “Não Lido”.
  Menu interativo: interface amigável via terminal.

Estrutura do Código
O projeto foi dividido em duas classes principais, aplicando os princípios da Programação Orientada a Objetos (POO).

  Classe Livro
    Responsável por representar o modelo de um livro, com atributos e comportamentos específicos.  
    Atributos principais:  
      titulo  
      autor  
      ano  
      genero  
      nacionalidade  
      status
      
      Métodos principais:
      marcar_lido()  
      marcar_nao_lido()  
      detalhes()
  
  Classe Biblioteca
    Gerencia a coleção de livros e todas as operações CRUD (Create, Read, Update, Delete).
      Métodos principais:
      coletar_dados_livros()
      adicionar_livro()
      listar_livros()
      buscar_livro()
      editar_livro()
      remover_livro()


Menu Interativo
  O sistema conta com um menu simples e intuitivo no terminal:
  ==============================
       BIBLIOTECA DO LAGARES
  ==============================
  1. Adicionar livro
  2. Listar livros
  3. Buscar livro
  4. Editar livro
  5. Remover livro
  6. Sair
  ==============================

  
Como Executar
  Clone o repositório
  git clone https://github.com/PhysicsManLG/SistemadeGerenciamentodeLivros_Python_GabrielLagares.git
  
  Acesse a pasta
  cd SistemadeGerenciamentodeLivros_Python_GabrielLagares


Execute o programa
  python biblioteca.py
  necessário ter o Python 3 instalado e configurado no PATH.


Aprendizados Técnicos
  Durante o desenvolvimento, foram aplicados conceitos fundamentais de:
    Programação Orientada a Objetos (POO)
    Estruturas de repetição e condicionais
    Manipulação de listas e strings
    Boas práticas de validação de entrada
    Organização modular de código
    Interação com o usuário via terminal

    
Planos de Evolução do Projeto
  Este é apenas o primeiro passo de um projeto que será expandido ao longo do tempo.
  As próximas versões terão como objetivo transformar o sistema em uma aplicação completa, moderna e conectada.


Próximas etapas planejadas:
  
  Banco de Dados:
  Implementar persistência de dados usando SQLite ou PostgreSQL, garantindo que os registros sejam salvos mesmo após o fechamento do programa.
  
  API RESTful:
  Criar uma API em Python (com Flask ou FastAPI) para permitir integração com outras aplicações e facilitar o acesso remoto aos dados da biblioteca.
  
  Versão Web:
  Desenvolver uma interface web responsiva usando frameworks como Django ou Flask, permitindo interação via navegador.
  
  Versão Mobile:
  Criar um aplicativo mobile (com Flutter, React Native ou Kivy) que consuma a API e ofereça o gerenciamento de livros no celular.
  
  Sistemas de Análise de Dados:
  Implementar dashboards e relatórios interativos sobre hábitos de leitura, autores mais lidos, gêneros preferidos e estatísticas personalizadas.


Objetivo Profissional
  Este projeto faz parte do meu portfólio como desenvolvedor Python Back-End, demonstrando minha evolução técnica, capacidade de estruturar sistemas e visão de longo prazo na criação de soluções completas e escaláveis.


Licença
  Este projeto é de uso livre para fins de estudo, aprendizado e portfólio.
  Desenvolvido por Gabriel Lagares – estudante de Análise e Desenvolvimento de Sistemas, com interesse em Python, APIs, Ciência de Dados e Engenharia de Software.
