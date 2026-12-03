# Distribuição das skills de Instagram

A fonte editável e o seletor de versões ficam em `meu-braco-direito-skills`. Gere a distribuição com `python3 build_release.py /caminho/para/app/assets/instagram-skills.zip` naquele repositório; o empacotador grava o SHA-256 do arquivo em `app/assets/instagram-skills.sha256`. O Docker inclui ambos ao copiar a aplicação. O loader verifica o pacote e os bytes da versão congelada pelo ensaio. Preserve as versões históricas na distribuição enquanto houver ensaios que dependam delas.
