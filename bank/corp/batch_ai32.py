# corp: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd134', 'hr_planner', 'A', 'houseboat', 'ടീം ഔട്ടിംഗിന് ഡേ ക്രൂയിസ് ആണോ നല്ലത്?', [('A', 'wide', 'ബൈജൂ, ഡേ ക്രൂയിസ് വേണോ ഓവർനൈറ്റ് വേണോ എന്ന് നോക്കണം.'), ('V', 'V', 'ലക്ഷ്മീ, ഇതിൽ ഏതാണ് നല്ലത് എന്ന് എങ്ങനെ അറിയും?'), ('A', 'A', 'ടീമിന്റെ താൽപര്യവും സമയവും അനുസരിച്ച് ചോദിക്കുക.'), ('V', 'wide', 'കൃത്യമായ പ്ലാനിങ് യാത്ര വളരെ എളുപ്പമാക്കും.')],
 'കൃത്യമായി ചോദിക്കുക\nസൂപ്പർ യാത്രയാക്കാം', topics.CTAS['corp'][0], theme='faq',
 cap_ml='ടീം ഔട്ടിംഗിന് ഡേ ക്രൂയിസ് ആണോ അതോ രാപ്പാർപ്പുള്ള യാത്രയാണോ നല്ലതെന്ന് കൃത്യമായി പ്ലാൻ ചെയ്യുക. സമയവും ആൾക്കാരുടെ എണ്ണവും അനുസരിച്ച് ചോദിച്ചു മനസ്സിലാക്കാം. നിങ്ങളുടെ അടുത്ത ടീം ഔട്ടിങ് എപ്പോഴാണ്?',
 cap_en="Decide whether a day cruise or overnight trip is better for your team outing. Plan according to your team's time and preferences. When is your next team trip?",
 cap_mg='Team outing-nu day cruise aano overnight aano nallathu ennathu plan cheyyuka. Aalkarude ennam anusarichu chodhikkuka. Ningalude adutha trip eppozhanu?')
