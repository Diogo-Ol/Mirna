# Mirna — App de Remédios · Especificação v1

## Visão geral
- **Nome do app: Mirna.** Logo: margarida branca com o rosto da Mirna (gatinha preta, olhos amarelos) no miolo amarelo, fundo lilás `#EBD6FB`. Estudo completo em `iconografia/index.html`.
Web app (PWA) instalado na tela inicial. Lembra a usuária de tomar os remédios,
controla o estoque de tudo que ela tem em casa e avisa o parceiro quando ela pula uma dose.

- **Usuária** (iPhone, iOS 16.4+): recebe lembretes, marca "tomei", gerencia remédios.
- **Parceiro** (Android): vê tudo, cadastra e edita remédios, recebe alertas. Não marca "tomei".
- Acesso por **link secreto** (um por pessoa, sem senha). O parceiro pode gerar um link novo pra ela (o antigo é invalidado).
- Fuso fixo: **America/Sao_Paulo**.
- Hospedagem: **Cloudflare** (plano grátis) — site + API + banco + checagem a cada minuto + Web Push.
- Push: **Declarative Web Push** no iPhone (iOS 18.4+, mais confiável); Web Push clássico (service worker) no Android.
- App personalizado pra ela (cores, nome, ícone próprios). Tom carinhoso: o app sempre chama ela de **"princesa"**. Mascote: **Mirna**, gatinha pretinha (olhos amarelos), que "fala" nas mensagens. Decisão: **não** usar o app Saúde da Apple.

## Modelo: Remédio
Todo item do estoque é um Remédio. Agenda é opcional.

| Campo | Obrigatório | Exemplo |
|---|---|---|
| Nome | sim | Anticoncepcional |
| Unidade | sim | comprimido / cápsula / ml / gotas / sachê |
| Quantidade em estoque | não | 18 |
| Validade | não | 03/2027 |
| Observação | não | "tomar com comida" |
| Uso | sim | **Só estoque** / **Se precisar** / **Agendado** |

Se **Agendado**:
- Dose por tomada (ex.: 1 comprimido)
- Horários: um ou mais (08:00, 20:00)
- Frequência: Todo dia / Dias da semana / Ciclo (X dias tomando, Y de pausa, com data de início do ciclo)
- Começa em (padrão hoje) e Termina em (opcional; sem data = contínuo)

Se **Se precisar**: dose por tomada + **intervalo mínimo** opcional (ex.: 6 h). Aparece em "Hoje" com [Tomei agora];
se tomar antes do intervalo, o app pede confirmação: "Você tomou há 2 h. O intervalo é 6 h. Tomar mesmo assim?".

Se **Ciclo** (ex.: anticoncepcional 21/7): mostra **contador da cartela** — "Dia 14 de 21 · pausa começa sáb · nova cartela dia 12".

Remover = **arquivar** (histórico preservado). Edições valem de hoje em diante; doses passadas não mudam.

## Regras de lembrete
- No horário: push pra ela "💊 Hora do {nome} ({dose})".
- Sem "tomei": novo push em +15, +30, +45 min.
- Sem resposta até +60 min: dose vira ❌ **pulou** e o parceiro recebe push.
- "Tomei" atrasado continua valendo (dose vira ✅ com o horário real).
- "Tomei" antecipado permitido: cancela os lembretes daquela dose.
- "Não vou tomar" (motivo opcional): dose vira ⏭️ pulada de propósito; **parceiro não é alertado**.
- "Desfazer" em dose marcada: volta a ⏳ e devolve o estoque.
- **Registro retroativo**: no Calendário, dá pra marcar dose passada como tomada informando o horário real ("tomei ontem 22h").
- **Sequência**: Hoje mostra "🔥 N dias sem esquecer" (dia conta se nenhuma dose ficou ❌; ⏭️ de propósito não quebra).

## Estoque
- Cada "tomei" desconta a dose do estoque (se o estoque estiver preenchido).
- **Acabando**: estoque ≤ 5 dias de consumo (calculado pela agenda) → push pros dois, uma vez por dia no máximo.
- [Comprei +N] repõe.
- **Vencendo** (se validade preenchida): aviso no app 30 dias antes; vencido aparece marcado.

## Saúde das notificações
- Push de teste no primeiro acesso e em Ajustes.
- Se o envio de push pra ela falhar (permissão removida / inscrição expirada): aviso vermelho no app dela
  e push pro parceiro "os lembretes dela pararam de funcionar".

## Telas
Barra inferior: **Hoje · Calendário · Estoque · Ajustes**

1. **Primeiro acesso** (uma vez): adicionar à tela de início (tutorial iPhone) → permitir notificações →
   **liberar o app nos modos Foco** (tutorial: Ajustes → Foco → cada modo → Apps → adicionar) → push de teste "Chegou? Sim/Não".
2. **Hoje**: banners (notificação com problema, estoque acabando, vencendo); doses do dia com status e [Tomei] / [Não vou tomar] / [desfazer]; seção "Se precisar" com [Tomei agora]. Parceiro vê sem os botões de marcar.
3. **Calendário**: mês com cada dia colorido (verde = tudo tomado, amarelo = parcial/pulado de propósito, vermelho = pulou, cinza = futuro/sem doses; marca de pausa do ciclo). Toque no dia → lista de doses do dia (passado: o que aconteceu, com motivos; futuro: o que está agendado).
4. **Estoque**: todos os remédios com quantidade, dias restantes e validade. Filtros: Em uso / Todos / Arquivados. [+ Adicionar].
5. **Detalhe do remédio**: estoque + [Comprei +N], validade, agenda, próximas doses, resumo do mês, [Editar].
6. **Formulário do remédio** (adicionar/editar): campos do modelo acima; a seção de agenda só aparece se Uso = Agendado.
7. **Ajustes**: status das notificações + [Testar]; [Exportar dados] (arquivo JSON); parceiro: [Gerar novo link dela], [Gerar meu link].

## Dados
- Backup: banco do Cloudflare (D1) com recuperação de pontos no tempo + exportação manual em Ajustes.

## Fora da v1
Diário de sintomas, PDF pro médico, consultas/receitas, interação medicamentosa (não fazer), orientação de "esqueci a pílula" (é bula/médico), adiar lembrete, troca de fuso/viagem, foto do remédio, horário de silêncio, tema escuro, gráficos.

## Recompensas (adicionado)
- Sequência = dias seguidos sem **esquecer** (pular de propósito não quebra). Mesma regra do jardim.
- A cada **7 dias**: selo da margarida dourada, a 7ª flor do jardim nasce dourada e a Mirna ganha um acessório
  (1ª semana laço rosa · 2ª margarida na orelha · 3ª óculos de coração · 4ª cachecol lilás).
- A cada **30 dias**: selo da lua, flor gigante cor-de-rosa, uma borboleta no jardim (até 3) e acessório especial
  (1º mês coroa · 2º capa de rainha · 3º tiara de lua).
- Tela **Conquistas** (tocar no jardim ou em "X dias sem esquecer"): selos, progresso e "Vestir a Mirna" (só a Lua escolhe).
- Parceiro vê aviso na tela Hoje quando ela completa um marco (vira notificação na fase 2).
- A princesa se chama **Luana**, apelido **Lua**: a Mirna alterna "princesa", "Lua" e "Luana".
