# season: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd082', 'monsoon_lover', 'A', 'houseboat', 'മഴക്കാലത്ത് മഴ പെയ്യുമോ എന്ന് അറിയാൻ', [('A', 'wide', 'ബൈജൂ, മഴക്കാലത്ത് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ മഴ ഉണ്ടാകുമോ?'), ('V', 'V', 'ലക്ഷ്മീ, അത് എങ്ങനെ മുൻകൂട്ടി അറിയാൻ സാധിക്കും?'), ('A', 'A', 'ഐഎംഡി പ്രവചനം നോക്കുക, വാട്സാപ്പിൽ ചോദിക്കുക.'), ('V', 'wide', 'തീരുമാനങ്ങൾ മുൻകൂട്ടി വാട്സാപ്പിൽ ഉറപ്പാക്കുക.')],
 'കാലാവസ്ഥ പരിശോധിക്കുക\nവിവരങ്ങൾ ചോദിച്ചറിയുക', topics.CTAS['season'][0], theme='faq',
 cap_ml='മഴക്കാലത്ത് യാത്ര ചെയ്യുമ്പോൾ കാലാവസ്ഥ എങ്ങനെ അറിയാം? ഐഎംഡി പ്രവചനം നോക്കുന്നത് എങ്ങനെയെന്ന് നോക്കൂ. ഈ വിവരം കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='How to check the weather during the monsoon? Look at the IMD forecast and verify details on WhatsApp. Send this to a friend.',
 cap_mg='Mazhakkalath yathra cheyumbol jalavastha engane ariyam? IMD pravachanam nokku.Ee vivaram koottukarkku ayachu kodukku.')

duo('snd084', 'summer_holiday', 'B', 'jetty', 'ചുണ്ടൻ വള്ളത്തിന്റെ നീളം എത്രയാണ്?', [('A', 'wide', 'അജ്മലേ, വള്ളംകളിയിൽ കാണുന്ന ചുണ്ടൻ വള്ളങ്ങളുടെ നീളം എത്രയുണ്ട്?'), ('V', 'V', 'ഫാത്തിമാ, അവയ്ക്ക് സാധാരണ വള്ളങ്ങളെക്കാൾ എത്ര വലിപ്പമുണ്ട്?'), ('A', 'A', 'നൂറു അടിയിലധികം നീളമുള്ളവയാണ് ചുണ്ടൻ വള്ളങ്ങൾ.'), ('V', 'wide', 'വള്ളംകളി കാണുമ്പോൾ ഈ പ്രത്യേകതകൾ ശ്രദ്ധിക്കൂ.')],
 'നൂറടി നീളം\nചുണ്ടൻ വള്ളങ്ങൾ', topics.CTAS['season'][0], theme='new',
 cap_ml='ചുണ്ടൻ വള്ളങ്ങളുടെ നീളം എത്രയാണെന്ന് അറിയാമോ? വള്ളംകളി കാണുമ്പോൾ ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ. ഈ വിവരം കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Do you know the length of snake boats? Notice this during boat races. Send this to someone who needs it.',
 cap_mg='Chundan vallangalude neelam ethrayaennu ariyamo? Vallamkali kanumbol ee karyangal śhradhikku. Ee vivaram koottukarkku ayachu kodukku.')

