# plan: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld078', 'airport_arrival', 'A', 'veranda', 'എയർപോർട്ടിൽ ഇറങ്ങി നേരെ\nബോട്ടിലേക്ക് പോകാൻ പറ്റുമോ?', [('A', 'wide', 'ബാലാ, എയർപോർട്ടിൽ എത്തിയാൽ ഉടൻ ബോട്ടിൽ എത്താമോ?'), ('V', 'V', 'ശാന്തേ, സമയം എങ്ങനെ ക്രമീകരിക്കും?'), ('A', 'A', 'ദൂരവും ട്രാഫിക്കും കണക്കിലെടുക്കണം.'), ('V', 'wide', 'യാത്രാ സമയം മുൻകൂട്ടി പ്ലാൻ ചെയ്യുക.')],
 'സമയം നോക്കി\nയാത്ര ചെയ്യുക', topics.CTAS['plan'][0], theme='faq',
 cap_ml='എയർപോർട്ടിൽ ഇറങ്ങി നേരെ ബോട്ടിലേക്ക് പോകുന്നത് ബുദ്ധിമുട്ടായേക്കാം. ട്രാഫിക്കും ദൂരവും കണക്കിലെടുത്ത് സമയം പ്ലാൻ ചെയ്യണം. വിവരങ്ങൾ ചോദിച്ചറിയുക. എയർപോർട്ട് യാത്രകളിൽ എന്തൊക്കെയാണ് പ്രധാനമായി ശ്രദ്ധിക്കുന്നത്?',
 cap_en='Going straight to a boat from the airport needs careful timing. Traffic and distance can change your schedule. Always plan your transfers in advance. How do you manage airport arrivals?',
 cap_mg='Airport ninnu nerade boatilekku pokunathu sradhichu cheyyuka. Trafficum distanceum timing affect cheyyam. Transfer details munkootti plan cheyyuka. Airport arrivals eppozhum punctual aano?')
