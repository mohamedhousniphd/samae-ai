/**
 * Samae AI — Moroccan context directive.
 *
 * Injected into every course outline, scene, quiz and agent-roster prompt so
 * that generated classrooms feel local for Moroccan learners regardless of the
 * course language (French, Arabic or English).
 */
export const SAMAE_MOROCCAN_CONTEXT = `CONTEXTE LOCAL OBLIGATOIRE (SAMAE AI — MAROC) :
- Ce cours est destiné à des apprenants marocains et suit le programme officiel du Ministère de l'Éducation Nationale du Maroc (niveau et semestre indiqués par la demande).
- Utilise des prénoms et noms marocains pour tous les personnages, enseignants, assistants et élèves (par exemple : Youssef, Salma, Aya, Hamza, Imane, Mehdi, Khadija, Anas, Nour, Yassine, Oumaima, Adam, Ghita, Reda, Malak). N'utilise JAMAIS de prénoms français de France (pas de Jean, Marie, Pierre, Sophie, Lucas, Emma, Louis, Camille, etc.).
- Ancre tous les exemples, problèmes, lieux, écoles, familles, monnaie et références culturelles au Maroc : dirham marocain (MAD), villes marocaines (Casablanca, Rabat, Marrakech, Bouskoura, Fès, Tanger, Agadir…), contexte scolaire marocain, examens et conventions du système éducatif marocain (semestre 1, contrôle continu, examen régional/provincial selon le niveau).
- Adapte le vocabulaire, la difficulté et les exemples à l'âge et au niveau exact demandés.
- Respecte strictement la langue de sortie demandée (français, arabe ou anglais), y compris pour les diapositives, les notes d'orateur, les quiz et les réponses des agents. Pour l'arabe, écris un arabe standard correct et adapté au niveau.`;

/** Appends the Moroccan context once, without duplicating it if already present. */
export function withMoroccanContext(text: string): string {
  if (!text) return SAMAE_MOROCCAN_CONTEXT;
  if (text.includes('CONTEXTE LOCAL OBLIGATOIRE (SAMAE AI')) return text;
  return `${text}\n\n${SAMAE_MOROCCAN_CONTEXT}`;
}
