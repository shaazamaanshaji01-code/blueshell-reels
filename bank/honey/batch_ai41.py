# honey: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd198', 'newly_married', 'A', 'houseboat', 'ഹണിമൂണിന് ഷെയറിങ് ബോട്ട് ഒഴിവാക്കണോ?\nഎന്തുകൊണ്ട് വേണ്ടാ?', [('A', 'wide', 'ബൈജൂ, ഹണിമൂണിന് ഷെയറിങ് ബോട്ട് വേണ്ട എന്ന് പറയാൻ കാരണം എന്താണ്?'), ('V', 'V', 'ലക്ഷ്മീ, സ്വകാര്യത കുറയും എന്നതാണ് പ്രധാന കാരണം.'), ('A', 'A', 'അത് വലിയൊരു പ്രശ്നമല്ലേ?'), ('V', 'wide', 'മറ്റുള്ളവരുമായി സ്ഥലം പങ്കിടേണ്ടി വരും.'), ('V', 'V', 'രണ്ട് പേർക്ക് മാത്രമായി ബോട്ട് എടുക്കുന്നതാണ് നല്ലത്.'), ('A', 'wide', 'ഞാൻ അത് തന്നെ വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പാക്കാം.')],
 'സ്വകാര്യത വേണമെങ്കിൽ\nതനിച്ചുള്ള ബോട്ട് നോക്കൂ', topics.CTAS['honey'][0], theme='faq',
 cap_ml='ഹണിമൂൺ യാത്രയിൽ സ്വകാര്യത കിട്ടാൻ ഷെയറിങ് ബോട്ട് ഒഴിവാക്കുന്നതാണ് നല്ലത്. രണ്ട് പേർക്ക് മാത്രമുള്ള ബോട്ട് ബുക്ക് ചെയ്യുക. ഇത് പ്ലാൻ ചെയ്യാൻ എന്തൊക്കെ ചോദിക്കണം?',
 cap_en='Avoid sharing boats for honeymoons to enjoy privacy. Book a private boat for just the two of you. What do you need to ask before confirming?',
 cap_mg='Honeymoon-nu sharing boat ozhivaakkunnathaanu nallathu. Randu perkk maathramulla boat edukkuka. Ithupole enthellokke chodikkanam?')
