# route: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd120', 'lake_vs_canal', 'A', 'canal', 'വെമ്പനാട് കായൽ vs ഗ്രാമ തോടുകൾ', [('A', 'wide', 'സുനിലേ, വലിയ കായലാണോ തോടാണോ ഇഷ്ടം?'), ('V', 'V', 'പ്രിയേ, രണ്ടും ഒരുപോലെ കാണാൻ പറ്റുമോ?'), ('A', 'A', 'പോകുന്ന വഴികൾ മാറി വരാം.'), ('V', 'wide', 'ആദ്യം തന്നെ ചോദിച്ചു മനസ്സിലാക്കൂ.')],
 'വഴികൾ കൃത്യമായി അറിയുക.\nനല്ല യാത്രയ്ക്ക് ആശംസകൾ.', topics.CTAS['route'][0], theme='crm',
 cap_ml='വെമ്പനാട് കായലും ഇടുങ്ങിയ തോടുകളും കാണാൻ ആഗ്രഹമുണ്ടോ? ഏത് വഴിയാണ് പോകുന്നതെന്ന് ആദ്യം ചോദിക്കുക. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Want to see both Vembanad lake and narrow canals? Always ask which route the boat takes. Share this with someone who needs to know.',
 cap_mg='Vembanad kayalum idungiya thodukalum kaanan agrahamundo? Ethu vazhiyaanu pokunnathu ennathu chodichu manassilaakku. ee vivaram kootukarkku ayachu kodukku.')
