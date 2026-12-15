# Futebol Global — canais esportivos para VLC

Playlist comunitária de canais classificados como esportivos no projeto [iptv-org/iptv](https://github.com/iptv-org/iptv). A lista pode incluir canais que passam futebol, mas também outras modalidades; não é uma agenda de jogos e não garante que uma partida específica esteja no ar.

## Usar no VLC

1. Abra **Mídia → Abrir fluxo de rede**.
2. Cole o endereço da playlist publicada no seu GitHub:

   `https://raw.githubusercontent.com/SEU-USUARIO/SEU-REPOSITORIO/main/canais-esportivos.m3u`

   Substitua `SEU-USUARIO` e `SEU-REPOSITORIO` pelos seus dados.

Também é possível baixar `canais-esportivos.m3u` e abrir o arquivo diretamente no VLC.

## Atualização automática

O workflow em `.github/workflows/atualizar-playlist.yml` atualiza a playlist diariamente, além de permitir execução manual pela aba **Actions** do GitHub. Ele usa como fonte a playlist pública de categoria Sports do iptv-org:

`https://iptv-org.github.io/iptv/categories/sports.m3u`

O workflow usa o `GITHUB_TOKEN` temporário fornecido pelo próprio GitHub Actions; não precisa inserir token pessoal no repositório.

## Importante

- O conteúdo é uma lista de endereços externos, não uma hospedagem de vídeo. A disponibilidade, a imagem, o áudio e a autorização de cada transmissão dependem da fonte original.
- Estar listado publicamente não é garantia de que uma transmissão esteja autorizada para todos os países. Confirme os direitos e as regras locais antes de retransmitir ou republicar links.
- Não inclua URLs privadas, credenciais, cookies, tokens de sessão, nem contorne DRM ou controles de acesso. Para serviços pagos, use os aplicativos oficiais e sua assinatura.
- Links podem parar de funcionar, exigir localização específica ou tocar apenas áudio. O projeto não promete transmissões de jogos específicos.
- O projeto original declara o código/listagem sob Unlicense; veja a licença e os avisos do [repositório upstream](https://github.com/iptv-org/iptv). A licença dos arquivos do projeto não concede direitos sobre programas ou transmissões vinculados.

## Estrutura

- `canais-esportivos.m3u` — playlist pronta para VLC.
- `scripts/atualizar_playlist.py` — baixa e valida a lista de origem.
- `.github/workflows/atualizar-playlist.yml` — atualiza a cópia no seu repositório.

## Créditos

Fonte da playlist: [iptv-org/iptv — Sports](https://iptv-org.github.io/iptv/categories/sports.m3u). Este repositório não é afiliado ao iptv-org.
