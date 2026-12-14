# honey: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd185', 'newly_married', 'A', 'homestay', 'കുട്ടനാട് യാത്രയ്ക്ക് എന്ത് നോക്കണം?', [('A', 'wide', 'ജോമോനേ, കുറഞ്ഞ സമയം കൊണ്ട് കാണാം.'), ('V', 'V', 'ടീനേ, എവിടെയൊക്കെ പോകാം?'), ('A', 'A', 'യാത്രാ വിവരങ്ങൾ ചോദിക്കൂ.'), ('V', 'wide', 'എല്ലാം കൃത്യമായി അറിയുക.')],
 'നല്ലൊരു യാത്രയ്ക്ക്\nതുടക്കം കുറിക്കൂ', topics.CTAS['honey'][0], theme='faq',
 cap_ml='ഹണിമൂൺ യാത്രയ്ക്കായി കുമരകം നല്ലതാണോ അതോ ആലപ്പുഴയോ? വാട്സാപ്പിൽ ചോദിച്ചു മനസ്സിലാക്കൂ. ഈ വിവരം മറ്റുള്ളവരിലേക്കും എത്തിക്കൂ.',
 cap_en='Kumarakom or Alleppey for honeymoon? Ask and learn the details on WhatsApp. Share this with your friends.',
 cap_mg='Kumarakom vs Alleppey eathu nallathu? WhatsApp-il chodichu manassilakku. Ithu mattullavarkkum ayachu kodukku.')

