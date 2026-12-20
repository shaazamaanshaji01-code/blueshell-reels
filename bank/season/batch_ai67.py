# season: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd325', 'festival_seeker', 'A', 'ferry', 'ഓണം സീസണിൽ ഹൗസ്ബോട്ട് അറിയേണ്ടതുണ്ട്', [('A', 'wide', 'ടോണീ, ഓണം സമയത്ത് ഹൗസ്ബോട്ട് യാത്രയ്ക്ക് പ്രത്യേക ശ്രദ്ധ വേണോ?'), ('V', 'V', 'മീരേ, തീർച്ചയായും, ഓണം ഒരു തിരക്കുള്ള സീസൺ ആണ്.'), ('A', 'A', 'റൂട്ടിലും സമയത്തിലും മാറ്റം വരുമോ?'), ('V', 'wide', 'തിരക്കിന് അനുസരിച്ച് സമയങ്ങളിൽ മാറ്റം വരാം.'), ('V', 'V', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.'), ('A', 'wide', 'ഞാൻ ഇക്കാര്യം ചോദിച്ച് ഉറപ്പുവരുത്താം.')],
 'ഓണം സീസൺ യാത്ര\nശ്രദ്ധിച്ച് പ്ലാൻ ചെയ്യുക.', topics.CTAS['season'][1], theme='faq',
 cap_ml='ഓണം സീസണിൽ ഹൗസ്ബോട്ട് യാത്ര പോകുന്നുണ്ടോ? തിരക്കുള്ള ഈ സമയത്ത് ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ അറിഞ്ഞിരിക്കുക. ഈ വിവരം നിങ്ങളുടെ കുടുംബഗ്രൂപ്പിൽ അയച്ചു കൊടുക്കൂ.',
 cap_en='Going on a houseboat trip during the Onam season? Know the things to keep in mind during this busy time. Send this info to your family group.',
 cap_mg='Onam seasonil houseboat yaathra pokunnundo? Thirakkulla ee samayathu ശ്രദ്ധikkenda kaaryangal arinjirikkuka. Ee vivaram ningalude kudumbagroopil ayachu kodukkoo.')
