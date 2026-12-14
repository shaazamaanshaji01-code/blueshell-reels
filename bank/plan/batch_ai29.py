# plan: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld144', 'train_arrival', 'A', 'jetty', 'ട്രെയിൻ ഇറങ്ങി നേരെ പോകാമോ?', [('A', 'wide', 'അജ്മലേ, ട്രെയിൻ ഇറങ്ങിയ ഉടൻ തന്നെ ബോട്ട് യാത്രയ്ക്ക് തയ്യാറാകാമോ?'), ('V', 'V', 'ഫാത്തിമാ, ലഗ്ഗേജും മറ്റ് കാര്യങ്ങളും ഒക്കെ എങ്ങനെ ക്രമീകരിക്കും?'), ('A', 'A', 'വരുന്ന സമയവും ലഗ്ഗേജും മുൻകൂട്ടി പ്ലാൻ ചെയ്യണം.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും കൃത്യമായി ചോദിച്ച് മനസ്സിലാക്കുക.')],
 'ട്രെയിൻ യാത്രയ്ക്കു ശേഷം\nസമയം പ്ലാൻ ചെയ്യുക', topics.CTAS['plan'][0], theme='crm',
 cap_ml='ട്രെയിൻ ഇറങ്ങി വരുമ്പോൾ ശ്രദ്ധിക്കേണ്ട യാത്രാ പ്ലാൻ.',
 cap_en='Planning your trip right after the train journey.',
 cap_mg='Train irangi nere pokaamo? Luggagum plan cheyyanam.')
