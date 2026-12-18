# corp: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd236', 'hr_planner', 'B', 'office', 'ടീം യാത്രയ്ക്ക് ഹെഡ്\u200cകൗണ്ട് എങ്ങനെ?', [('A', 'wide', 'രാഹുലേ, HR പ്ലാൻ. ടീം യാത്രയിൽ എത്ര പേർ കയറും?'), ('V', 'V', 'നേഹേ, ആളുകളുടെ എണ്ണം കൃത്യമായി ബുക്കിംഗിൽ അറിയിക്കണം.'), ('A', 'A', 'ശേഷിയില്ലെങ്കിൽ എന്ത് ചെയ്യും?'), ('V', 'wide', 'മുമ്പേ അറിയിച്ചില്ലെങ്കിൽ പ്രശ്നം വരാം.'), ('V', 'V', 'അഡീഷണൽ ഓപ്ഷനുകൾ ചോദിക്കണം.'), ('A', 'wide', 'ശരി. എണ്ണം എഴുതിച്ച് അയയ്ക്കാം.')],
 'ഹെഡ്\u200cകൗണ്ട്\nകൃത്യമായി അറിയിക്കൂ', topics.CTAS['corp'][0], theme='faq',
 cap_ml='ടീം യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ ആളുകളുടെ എണ്ണം കൃത്യമായി അറിയിക്കുക. ശേഷിയില്ലെങ്കിൽ പ്രശ്നം വരും. നിങ്ങളുടെ ടീമിന്റെ എണ്ണം എഴുതിച്ച് അയയ്ക്കൂ.',
 cap_en="When planning a team trip, inform the exact headcount. If capacity is exceeded, problems arise. Send your team's headcount in writing.",
 cap_mg='Team trip plan cheyyumbol aalukude ennam kirichitayami ariyikkuka. Sheshiyillaenkill problem varum. Ninge teaminte ennam ezuthikkka ayykku.')

