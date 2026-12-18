# season: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd297', 'long_weekend', 'B', 'balcony', 'ഒക്ടോബർ-മാർച്ച് വേഴ്സസ് ഏപ്രിൽ-മെയ്:\nഏതാണ് നല്ല സമയം?', [('A', 'wide', 'വിവേക്, ആലപ്പുഴ യാത്രയ്ക്ക് ഏറ്റവും നല്ല സമയം ഏതാണ്? ഒക്ടോബറാണോ അതോ ഏപ്രിൽ മാസമാണോ?'), ('V', 'V', 'അമ്മൂ, രണ്ടിനും അതിന്റേതായ പ്രത്യേകതകളുണ്ട്. ഒക്ടോബർ മുതൽ മാർച്ച് വരെ നല്ല കാലാവസ്ഥയാണ്.'), ('A', 'A', 'അപ്പോൾ ഏപ്രിൽ, മെയ് മാസങ്ങളിലോ?'), ('V', 'wide', 'അന്ന് നല്ല ചൂടായിരിക്കും. പക്ഷേ തിരക്ക് കുറവായിരിക്കാൻ സാധ്യതയുണ്ട്.'), ('V', 'V', 'സീസൺ അനുസരിച്ച് ക്രൂയിസിംഗ് സമയത്തിലും മാറ്റങ്ങൾ വന്നേക്കാം. അത് ചോദിക്കണം.'), ('A', 'wide', 'കാലാവസ്ഥ നോക്കി സമയം തിരഞ്ഞെടുക്കുന്നത് തന്നെയാവും ഏറ്റവും നല്ലത്.')],
 'നിങ്ങളുടെ സൗകര്യം നോക്കി\nസമയം തിരഞ്ഞെടുക്കൂ', topics.CTAS['season'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയ്ക്ക് ഏത് മാസമാണ് നല്ലത്? ഓരോ സീസണിലെയും പ്രത്യേകതകൾ അറിഞ്ഞു പ്ലാൻ ചെയ്യൂ. നിങ്ങളുടെ ഫേവറിറ്റ് സീസൺ ഏതാണ്?',
 cap_en='Which is the best month for an Alleppey houseboat trip? Plan your trip knowing the features of each season. Which is your favorite season?',
 cap_mg='Alleppey houseboat yathraykk eathu masamanu nallathu? Oro seasonileyum prathyekathakal arinju plan cheyyu. Ningalude favorite season eathaanu?')
