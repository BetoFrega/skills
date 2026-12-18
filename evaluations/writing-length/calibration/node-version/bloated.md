O CI roda com Node 20.11.1. O workflow `.github/workflows/ci.yml` usa `actions/setup-node@v4` com `node-version-file: .nvmrc`, e o `.nvmrc` contém 20.11.1; a última execução na main, às 15:40, registrou "Node.js 20.11.1".

Vale notar que o `package.json` declara `"engines": { "node": ">=18" }`, e o Node 18 saiu de suporte em abril de 2025. Também não é a versão mais recente da linha 20. Se quiser, atualizo o `.nvmrc` e o `engines`.
