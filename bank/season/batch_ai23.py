# season: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd096', 'monsoon_lover', 'B', 'houseboat', 'മഴക്കാലത്ത് മഴ പെയ്യുമോ?', [('A', 'wide', 'ബൈജൂ, മഴക്കാലത്ത് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ മഴ പെയ്യുമോ എന്ന് ഉറപ്പില്ല.'), ('V', 'V', 'ലക്ഷ്മീ, അത് എങ്ങനെ മുൻകൂട്ടി അറിയാൻ പറ്റും?'), ('A', 'A', 'യാത്രയ്ക്ക് മുൻപ് കേന്ദ്ര കാലാവസ്ഥ വകുപ്പിന്റെ പ്രവചനം നോക്കുക.'), ('V', 'wide', 'കാലാവസ്ഥ നോക്കി മാത്രം യാത്ര പ്ലാൻ ചെയ്യുക.')],
 'കാലാവസ്ഥ നോക്കൂ\nസുരക്ഷിതമായി യാത്ര ചെയ്യൂ', topics.CTAS['season'][1], theme='faq',
 cap_ml='മഴക്കാല യാത്രയിൽ കാലാവസ്ഥ അറിയാൻ കേന്ദ്ര കാലാവസ്ഥ വകുപ്പിന്റെ വെബ്സൈറ്റ് നോക്കുക. ഈ വിവരം കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Check the IMD forecast before your monsoon trip. Send this video to your friend.',
 cap_mg='Mazhakalath yathrakku munpu IMD forecast nokku. ee reel friendinu ayachukodukku.')

duo('snd102', 'winter_visitor', 'B', 'ferry', 'മാറുന്ന യാത്രാ സമയങ്ങൾ.', [('A', 'wide', 'ടോണീ, സീസൺ ദിവസങ്ങളിൽ യാത്രാ സമയങ്ങളും റൂട്ടുകളും വ്യത്യാസപ്പെടാം.'), ('V', 'V', 'മീരേ, ഇത് ഓരോ ദിവസവും മാറുമോ?'), ('A', 'A', 'ഓരോ ദിവസത്തെയും വിവരങ്ങൾ ബോട്ട് ഉടമയോട് ചോദിക്കുക.'), ('V', 'wide', 'വ്യക്തമായ ധാരണയോടെ മാത്രം യാത്ര ചെയ്യുക.')],
 'വ്യത്യസ്തമാകാം\nചോദിച്ചു മനസ്സിലാക്കുക', topics.CTAS['season'][0], theme='new',
 cap_ml='സീസൺ ദിവസങ്ങളിൽ റൂട്ടും സമയവും മാറാറുണ്ട്. നേരിട്ട് ചോദിച്ചു മനസ്സിലാക്കുക. സീസൺ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Routes and timings can change during season days.',
 cap_mg='Season daysil routum samayavum maram. chodichu manassilakkuka.')

