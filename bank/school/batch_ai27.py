# school: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('scd115', 'college_rep', 'A', 'hotellobby', 'കോളേജ് ഗ്രൂപ്പിനായി ഈ റീൽ', [('A', 'wide', 'ജെയ്സൺ, റൂട്ടും സമയവും ആര് തീരുമാനിക്കും?'), ('V', 'V', 'നീതൂ, ഓപ്പറേറ്ററോട് ചോദിച്ചു മനസ്സിലാക്കുക.'), ('A', 'A', 'എല്ലാ കാര്യങ്ങളും വാട്സാപ്പിൽ വാങ്ങുക.'), ('V', 'wide', 'സംശയങ്ങൾ ഒന്നും ബാക്കി വെയ്ക്കരുത്.')],
 'എഴുതി വാങ്ങ്\nവിശ്വസിച്ച് യാത്ര ചെയ്യാം', topics.CTAS['school'][0], theme='crm',
 cap_ml='കോളേജ് ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്ന കൂട്ടുകാർക്കായി ഈ റീൽ അയച്ചു കൊടുക്കൂ. റൂട്ടും സമയവും ഒരിക്കലും ഉറപ്പിച്ചു പറയാൻ ആകില്ല.',
 cap_en='Planning a college trip? Send this to your friend who is organizing the houseboat trip.',
 cap_mg='College group-inaayi ee reel anachhu kodukku. Route-um samayamum operator-odu chodhichu vaanguka.')

