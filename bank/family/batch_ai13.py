# family: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmt057', 'joint_family', 'B', 'houseboat', '3 കാര്യം: വലിയ കുടുംബ യാത്രയ്ക്ക്!', [('A', 'wide', 'ബൈജൂ, എല്ലാവർക്കും ഒരേ ബോട്ടിൽ സൗകര്യങ്ങൾ കിട്ടുമോ?'), ('V', 'V', 'ലക്ഷ്മീ, മുറികളുടെ എണ്ണവും അതിഥികളുടെ പരിധിയും അറിയാമോ?'), ('A', 'A', 'ഓരോ ബോട്ട് അനുസരിച്ച് ഇവ വ്യത്യാസപ്പെടാം.'), ('V', 'wide', 'ആവശ്യങ്ങൾ വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പാക്കൂ.')],
 'വലിയ കുടുംബ യാത്രയ്ക്ക്\nചോദിച്ച് ഉറപ്പിക്കുക', topics.CTAS['family'][0], theme='tip',
 cap_ml='വലിയ കുടുംബമായി യാത്ര ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ. മുറികളുടെ എണ്ണവും സൗകര്യങ്ങളും ഓരോ ബോട്ടിനും മാറും. വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പിക്കുക.',
 cap_en='3 things for large family trips. Room counts and guest limits vary by boat. Always ask and confirm on WhatsApp.',
 cap_mg='Valiya kutumbamayi yatra cheyyumbol sradhikkendathaaya 3 karyangal. Room-ukalude ennam boat anusarichu maarum. Whatsapp-il chodikkuka.')
