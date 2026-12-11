# corp: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd016', 'award_trip', 'B', 'veranda', 'അവാർഡ് വിന്നേഴ്സിന്\nവേണ്ടിയുള്ള യാത്ര', [('A', 'wide', 'ബാലാ, വിന്നേഴ്സിന് ഫുഡ് മെനു ഇഷ്ടപ്പെട്ടില്ല'), ('V', 'V', 'ശാന്തേ, അതൊരു വിഷമമായി'), ('A', 'A', 'മെനുവും ആക്ടിവിറ്റികളും മുൻകൂട്ടി ചോദിക്കണം'), ('V', 'wide', 'ഓരോ ബോട്ടിന്റെയും നിയമങ്ങൾ മാറും')],
 'മെനുവിലുമുണ്ട്\nചില കാര്യങ്ങൾ', topics.CTAS['corp'][0], theme='faq',
 cap_ml='അവാർഡ് വിന്നേഴ്സിനായി യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ ഫുഡ് മെനുവും ആക്ടിവിറ്റികളും മുൻകൂട്ടി ചോദിക്കുക. മെനു ചോദിച്ചോ?',
 cap_en='When planning a trip for award winners, ask about the food menu and activities in advance. Did you ask for the menu?',
 cap_mg='Award winners-inaayi yaathra plan cheyyumbol food menu-um activities-um munkkootti chodikkuka. Menu chodicho?')

duo('cpt017', 'hr_planner', 'A', 'office', '3 കാര്യം: കോർപ്പറേറ്റ്\nയാത്ര സൂപ്പറാക്കാൻ', [('A', 'wide', 'രാഹുലേ, ഒന്നാമത് കൃത്യമായ റിപ്പോർട്ടിംഗ് ടൈം പറയുക'), ('V', 'V', 'നേഹേ, രണ്ടാമത് സിംഗിൾ കോൺടാക്റ്റ് വെക്കുക'), ('A', 'A', 'മൂന്നാമത് എല്ലാ കാര്യങ്ങളും വാട്സാപ്പിൽ വാങ്ങുക'), ('V', 'wide', 'ഇത്രയും ചെയ്താൽ യാത്ര കുഴപ്പമില്ലാതെ നടക്കും')],
 'കാര്യങ്ങൾ കൃത്യമായാൽ\nയാത്ര ഹാപ്പി', topics.CTAS['corp'][0], theme='tip',
 cap_ml='കോർപ്പറേറ്റ് യാത്ര സൂപ്പറാക്കാൻ ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. റിപ്പോർട്ടിംഗ് ടൈം അറിയിച്ചോ?',
 cap_en='Keep these three things in mind to make your corporate trip smooth. Did you share the reporting time?',
 cap_mg='Corporate yaathra super aakkaan ee moonu karyangal shraddikkuka. Reporting time ariyicho?')

duo('cpd018', 'startup_team', 'A', 'houseboat', 'സ്റ്റാർട്ടപ്പ് തുടങ്ങുന്ന\nനിങ്ങളുടെ സുഹൃത്തിന്', [('A', 'wide', 'ബൈജൂ, പുതിയ ടീമുമായി ഔട്ടിംഗ് പോകാൻ നോക്കുന്നു'), ('V', 'V', 'ലക്ഷ്മീ, എങ്കിൽ ഈ വീഡിയോ അയച്ചുകൊടുക്കൂ'), ('A', 'A', 'ബോർഡിംഗ് പോയിന്റും ടൈമും ചോദിക്കാൻ പറയൂ'), ('V', 'wide', 'എല്ലാ കാര്യങ്ങളും വാട്സാപ്പിൽ വാങ്ങാൻ പറയൂ')],
 'പുതിയ സുഹൃത്തുക്കൾക്ക്\nഈ വീഡിയോ അയക്കൂ', topics.CTAS['corp'][0], theme='crm',
 cap_ml='സ്റ്റാർട്ടപ്പ് തുടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഈ വീഡിയോ അയച്ചുകൊടുക്കൂ. പുതിയ സംരംഭം തുടങ്ങിയ ആ സുഹൃത്തിന് ഇത് അയക്കൂ.',
 cap_en='Send this video to your friend who is starting a startup. Send this to your friend starting a new venture.',
 cap_mg='Startup thudangunna ningalude suhruthinu ee video ayachukodukku. Puthiya samrambham thudangiya aa suhruthinu ithu ayakku.')

