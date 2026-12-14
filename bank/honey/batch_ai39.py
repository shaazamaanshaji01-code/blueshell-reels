# honey: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd187', 'surprise_planner', 'B', 'canal', 'സൂര്യൻ മറയുന്ന സമയം ബോട്ട് എവിടെ?', [('A', 'wide', 'സുനിലേ, സൂര്യാസ്തമയ സമയം കായലിൽ കാഴ്ചകൾ കാണാം.'), ('V', 'V', 'പ്രിയേ, ബോട്ട് എവിടെയായിരിക്കും നിർത്തുക?'), ('A', 'A', 'ഇത് ഓരോ ബോട്ടിന്റെ യാത്രയെ ആശ്രയിച്ചിരിക്കുന്നു.'), ('V', 'wide', 'മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക.')],
 'സൂര്യസ്തമയ കാഴ്ച\nകൃത്യമായി ചോദിക്കൂ', topics.CTAS['honey'][0], theme='faq',
 cap_ml='സൂര്യൻ അസ്തമിക്കുന്ന സമയത്ത് ബോട്ട് എവിടെയായിരിക്കും എന്ന് ചോദിക്കുന്നത് നല്ലതാണ്. ഓരോരുത്തരുടെ റൂട്ട് മാറും.',
 cap_en='Where will the boat be during sunset? It varies by route, so always ask the operator in advance.',
 cap_mg='Sunset time-il boat evide aayirikkum? Route pole marum, athu mumbey chodichu manassilakkuka.')

duo('hnd190', 'nri_couple', 'B', 'jetty', 'ഹണിമൂൺ യാത്രയ്ക്ക് എന്ത് ശ്രദ്ധിക്കണം?', [('A', 'wide', 'അജ്മലേ, ആദ്യമായി പോകുന്നവർ പല കാര്യങ്ങളും മറക്കുന്നു.'), ('V', 'V', 'ഫാത്തിമാ, സമയം വളരെ പ്രധാനമാണ്.'), ('A', 'A', 'എല്ലാ വിവരങ്ങളും എഴുതി ചോദിച്ചു വാങ്ങുക.'), ('V', 'wide', 'യാത്ര പ്രശ്നരഹിതമാക്കാം.')],
 'വിവരങ്ങൾ ചോദിക്കൂ\nസംശയങ്ങൾ തീർക്കൂ', topics.CTAS['honey'][0], theme='new',
 cap_ml='ഹണിമൂൺ യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ ചെറിയ കാര്യങ്ങൾ പോലും ശ്രദ്ധിക്കുക. സംശയങ്ങൾ വാട്സാപ്പിൽ ചോദിച്ചു വ്യക്തമാക്കുക.',
 cap_en='Keep small details in mind while planning a honeymoon trip. Clear all doubts via chat before you go.',
 cap_mg='Honeymoon plan cheyumbol ellam details-um chodichu manassilakkuka. WhatsApp-il chodikkan marakkanda.')
