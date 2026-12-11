# check: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd058', 'online_booker', 'B', 'jetty', 'വാട്സാപ്പിൽ എല്ലാം എഴുതി വാങ്ങിയോ.', [('A', 'wide', 'അജ്മലേ, സംസാരിച്ചത് മാത്രം പോരാ.'), ('V', 'V', 'ഫാത്തിമാ, എഴുതി വാങ്ങണോ അത്.'), ('A', 'A', 'ഉറപ്പുകൾ വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങൂ.'), ('V', 'wide', 'പിന്നീട് തർക്കം ഒഴിവാക്കാം.')],
 'എഴുത്ത് വേണം.\nസുരക്ഷിതമായി യാത്ര ചെയ്യൂ.', topics.CTAS['check'][0], theme='crm',
 cap_ml='വാക്കുകൾ കൊണ്ട് മാത്രം കാര്യങ്ങൾ ഉറപ്പിക്കരുത്. വാട്സാപ്പിൽ എഴുതി ചോദിച്ചു വാങ്ങുക. യാത്ര സുരക്ഷിതമാക്കൂ.',
 cap_en='Do not rely only on verbal promises. Get everything in writing on WhatsApp. Make your trip safe.',
 cap_mg='Vakkukal kondu mathram karyangal urappikkaruth. Whatsappil ezhuthi chodichu vanguka. Yathra surakshithamakku.')
