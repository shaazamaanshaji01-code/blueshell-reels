# family: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd168', 'first_family_trip', 'B', 'canal', 'ആദ്യ യാത്രയിൽ ഏത് സമയം മികച്ചത്?', [('A', 'wide', 'സുനിലേ, ആദ്യമായി കുടുംബത്തോടൊപ്പം പോകും. ഏത് സമയം മികച്ചത്?'), ('V', 'V', 'പ്രിയേ, സൂര്യൻ കൂളാകുന്ന സമയം മികച്ചത്. പകൽ കാലത്ത് ചൂട് കൂടുതലായിരിക്കും.'), ('A', 'A', 'രാത്രിയിൽ യാത്ര ചെയ്യാൻ പറ്റുമോ?'), ('V', 'wide', 'ഒവർനൈറ്റ് യാത്രയ്ക്ക് മുൻകൂട്ടി ചോദിക്കണം. ടൈമിംഗ് ഓരോ ദിവസവും മാറാം.'), ('V', 'V', 'വാട്സാപ്പിൽ ടൈമിംഗ് ചോദിച്ച് എഴുതി വാങ്ങുക.'), ('A', 'wide', 'അപ്പോൾ കുടുംബം സന്തോഷിതരായിരിക്കും.')],
 'ആദ്യ യാത്ര\nഇത് അയക്കൂ', topics.CTAS['family'][0], theme='faq',
 cap_ml='ആദ്യ കുടുംബ യാത്രയിൽ സമയം ശ്രദ്ധിക്കുക. ചൂട് കുറഞ്ഞ സമയം മികച്ചത്. ടൈമിംഗ് ഓരോ ദിവസവും മാറാം. മുൻകൂട്ടി ചോദിക്കുക. ആദ്യ യാത്രാ പദ്ധതി ഉണ്ടോ?',
 cap_en='Pay attention to timing on your first family trip. Cooler times are better. Timings change daily. Ask in advance. Planning your first trip?',
 cap_mg='Adya kudumbam yatrayil samayam shradhikkuka. Choot kurindha samayam michchat. Timing change daily. Munnutti chodikkanu. Adya yapra ppathi undo?')

duo('fmd169', 'non_swimmers', 'A', 'sunset', 'നീന്തൽ അറിയാത്തവർ ഡെക്കിൽ ശ്രദ്ധിക്കൂ!', [('A', 'wide', 'ലിജോ, എനിക്ക് നീന്തൽ അറിയില്ല. ഡെക്കിൽ നിൽക്കാൻ പറ്റുമോ?'), ('V', 'V', 'രശ്മീ, പറ്റും, പക്ഷേ ലൈഫ് ജാക്കറ്റ് ധരിക്കണം. ഓപ്പൺ ഡെക്കിൽ എപ്പോഴും.'), ('A', 'A', 'കുട്ടികൾക്കും അതുപോലെയാണോ?'), ('V', 'wide', 'അതെ, കുട്ടികളെയും മുതിർന്നവരെയും ഓപ്പൺ ഡെക്കിൽ നിർത്തരുത്. സുരക്ഷിതമായി നിൽക്കുക.'), ('V', 'V', 'ലൈഫ് ജാക്കറ്റ് ഉണ്ടോ എന്ന് മുൻകൂട്ടി ചോദിക്കുക.'), ('A', 'wide', 'അപ്പോൾ ലൈഫ് ജാക്കറ്റ് എടുത്ത് ധരിച്ച് പോകാം.')],
 'നീന്തൽ അറിയില്ല\nഇത് അയക്കൂ', topics.CTAS['family'][0], theme='crm',
 cap_ml='നീന്തൽ അറിയാത്തവർ ഓപ്പൺ ഡെക്കിൽ നിൽക്കുമ്പോൾ ലൈഫ് ജാക്കറ്റ് ധരിക്കുക. കുട്ടികളെയും ശ്രദ്ധിക്കുക. മുൻകൂട്ടി ലൈഫ് ജാക്കറ്റ് ചോദിക്കുക. നീന്തൽ അറിയാത്തവർ പോകുന്നുണ്ടോ?',
 cap_en='Non-swimmers should wear life jackets on open decks. Keep children safe too. Ask for life jackets in advance. Are non-swimmers traveling with you?',
 cap_mg='Neenathal ariyaathavar open deck-il nilkum pole life jacket dharikkuka. Kuttikalayum shraddikkuka. Munnutti life jacket chodikkanu. Neenathal ariyaathavar pokunna undo?')

duo('fmd170', 'kids_small', 'B', 'veranda', 'കുട്ടികൾക്ക് സ്പൈസി മീൽ വേണ്ടാണോ?', [('A', 'wide', 'ബാലാ, കുട്ടികൾക്ക് ബോട്ടിൽ മിഠായി മീൽ കിട്ടുമോ?'), ('V', 'V', 'ശാന്തേ, മെനു ഓരോ ദിവസവും മാറാം. കുട്ടികൾക്കായി മിൽഡ് ഫുഡ് ചോദിക്കണം.'), ('A', 'A', 'എന്റെ മകന് സ്പൈസി കഴിക്കാൻ പറ്റില്ല.'), ('V', 'wide', 'മെനു ചോദിച്ച് എഴുതി വാങ്ങുക. പ്രത്യേകമായി മിൽഡ് ഫുഡ് ചോദിക്കുക.'), ('V', 'V', 'വാട്സാപ്പിൽ മെനു ചോദിച്ച് റസ്പോൺസ് ലഭിക്കാൻ ശ്രമിക്കൂ.'), ('A', 'wide', 'അപ്പോൾ കുട്ടിക്ക് അരിവേഗം കഴിക്കാം.')],
 'കുട്ടികൾക്കായി\nഇത് അയക്കൂ', topics.CTAS['family'][0], theme='new',
 cap_ml='കുട്ടികൾക്ക് മിൽഡ് ഫുഡ് വേണോ? മെനു ഓരോ ദിവസവും മാറാം. മുൻകൂട്ടി മിൽഡ് ഫുഡ് ചോദിക്കുക. എഴുതി വാങ്ങുക. കുട്ടികൾക്കായി മെനു ചോദിക്കുന്നുണ്ടോ?',
 cap_en='Do kids need mild food? Menus change daily. Ask for mild food in advance. Get it in writing. Are you asking for a menu for kids?',
 cap_mg='Kuttikalukku mild food verno? Menu change daily. Munnutti mild food chodikkanu. Ezhuthi vaanguka. Kuttikalukku menu chodikkanunno?')
