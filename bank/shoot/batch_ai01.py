# shoot: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('shd003', 'family_photos', 'B', 'sunset', 'കുടുംബ ഫോട്ടോ, സന്ധ്യയിൽ ശ്രദ്ധ?', [('A', 'wide', 'ലിജോ, കുടുംബം ഹൗസ്\u200cബോട്ടിൽ സന്ധ്യാസമയത്തിൽ ഫോട്ടോ എടുക്കണം, പക്ഷേ സുരക്ഷാ കാര്യം ഭയമാണ്.'), ('V', 'V', 'രശ്മീ, ഡെക്കിൽ കുട്ടികളെ എങ്ങനെ സുരക്ഷിതമാക്കാം?'), ('A', 'A', 'എല്ലാവർക്കും ലൈഫ് ജാക്കറ്റ്, പ്രത്യേകിച്ച് കുട്ടികൾക്ക്, ഡെക്ക് അതിരുകൾ ശ്രദ്ധിക്കുക.'), ('V', 'wide', 'ലൈഫ് ജാക്കറ്റ് + ശ്രദ്ധ = സുരക്ഷ.')],
 'ലൈഫ് ജാക്കറ്റുകൾ എല്ലായ്പ്പോഴും\nഡെക്ക് സുരക്ഷിതമാക്കൂ', topics.CTAS['shoot'][0], theme='new',
 cap_ml='കുടുംബ ഫോട്ടോ ഷൂട്ട് സന്ധ്യാസമയത്തിൽ സുരക്ഷ പ്രധാനമാണ്. എല്ലാവർക്കും ലൈഫ് ജാക്കറ്റ്, ഡെക്ക് അറ്റം ശ്രദ്ധിക്കുക. നിങ്ങളുടെ കുട്ടികൾ സുരക്ഷിതമാണോ?',
 cap_en='Family photo shoots at sunset need safety. Ensure life jackets for all and watch deck edges. Are your kids safe?',
 cap_mg='Family photo sunset safety important. Ellaarkkum life jacket, deck edge nokku. Kids safe ano?')
