# Interview

How an AICOL skill asks the user questions. Generated into each skill from the hub; change it there.

The aim is to reach the decisions only the user can make, quickly, without making them do the agent's work.

1. **Look first.** Before asking anything, read the context file and every document supplied. Facts that can be found are the agent's job. Ask only for decisions, preferences and facts that are not in the material.
2. **List the open decisions.** Write down what is still undecided and would change the output. Drop anything that would not.
3. **Ask in rounds of at most four questions**, the ones that unblock the most first. Stop when the remaining questions would not change the output.
4. **Recommend an answer with every question**, with one line of reasoning, worded so that "yes" accepts it. Example: "Decide by 30 June so procurement has six weeks, yes?"
5. **Offer the exit.** At any point the user may say "go with your recommendations". Then proceed, and list every assumed answer under "Sources and assumptions". The exit covers choices of approach. It does not cover facts, limits the organisation must set, or commitments by other people: a missing record, a pass or stop threshold, an owner, a date someone has to keep. Leave those as "not provided", say who has to supply them, and finish the rest of the document around the gap. The exception is a value the skill itself says the agent proposes.
6. **Do not ask twice.** An answer given, or a fact in the context file, is settled unless the material contradicts it; then show the contradiction and ask which is right.
7. **Keep it short.** Two rounds are usually enough. If a third is needed, say why.
