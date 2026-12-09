"""Read-only bounded Jetty context/package-path diagnostic for WEB-152."""
import importlib.util,json,shlex
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('commission',ROOT/'scripts/commission-mobile.py')
C=importlib.util.module_from_spec(s);s.loader.exec_module(C);cfg=C.configuration()
with C.ssh(cfg) as ssh:
 name=shlex.quote(cfg['unraid_container_name'])
 print(C.remote(ssh,'docker exec '+name+" find /opt/sagetv/server/jetty -maxdepth 3 -type f -name '*.xml'"))
 print(C.remote(ssh,'docker exec '+name+" find /opt/sagetv/server/jetty -maxdepth 4 -type f -name miniclient.html -exec sha256sum {} +"))
 print(C.remote(ssh,'docker exec '+name+" find /tmp -maxdepth 4 -type f -name miniclient.html -exec sha256sum {} +"))
 print(C.remote(ssh,'docker exec '+name+" find /opt/sagetv/server/jetty/work -maxdepth 3 -type f -name '*extract*' -exec stat -c '%y %n' {} +"))
 print(C.remote(ssh,'docker exec '+name+" stat -c '%y %n' /opt/sagetv/server/jetty/webapps/SageTVWebPlayer.war /opt/sagetv/server/jetty/work/jetty-0_0_0_0-8080-SageTVWebPlayer_war-_SageTVWebPlayer-any-/webapp/miniclient.html"))
