  Using cached importlib_resources-6.5.2-py3-none-any.whl.metadata (3.9 kB)
Requirement already satisfied: jinja2<4.0 in /home/codespace/.local/lib/python3.14/site-packages (from gradio==4.44.0->-r requirements.txt (line 1)) (3.1.6)
Collecting markupsafe~=2.0 (from gradio==4.44.0->-r requirements.txt (line 1))
  Using cached MarkupSafe-2.1.5.tar.gz (19 kB)
  Installing build dependencies ... done
  Getting requirements to build wheel ... done
  Preparing metadata (pyproject.toml) ... done
Collecting matplotlib~=3.0 (from gradio==4.44.0->-r requirements.txt (line 1))
  Using cached matplotlib-3.11.2-cp314-cp314-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl.metadata (80 kB)
Requirement already satisfied: numpy<3.0,>=1.0 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from gradio==4.44.0->-r requirements.txt (line 1)) (2.5.5)
Requirement already satisfied: orjson~=3.0 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from gradio==4.44.0->-r requirements.txt (line 1)) (3.13.0)
Requirement already satisfied: packaging in /home/codespace/.local/lib/python3.14/site-packages (from gradio==4.44.0->-r requirements.txt (line 1)) (26.3)
Collecting pandas<3.0,>=1.0 (from gradio==4.44.0->-r requirements.txt (line 1))
  Using cached pandas-2.3.3-cp314-cp314-manylinux_2_24_x86_64.manylinux_2_28_x86_64.whl.metadata (91 kB)
Collecting pillow<11.0,>=8.0 (from gradio==4.44.0->-r requirements.txt (line 1))
  Using cached pillow-10.4.0.tar.gz (46.6 MB)
  Installing build dependencies ... done
  Getting requirements to build wheel ... done
  Preparing metadata (pyproject.toml) ... done
Requirement already satisfied: pydantic>=2.0 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from gradio==4.44.0->-r requirements.txt (line 1)) (2.14.4)
Requirement already satisfied: pydub in /usr/local/python/3.14.2/lib/python3.14/site-packages (from gradio==4.44.0->-r requirements.txt (line 1)) (0.25.1)
Requirement already satisfied: python-multipart>=0.0.9 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from gradio==4.44.0->-r requirements.txt (line 1)) (0.0.34)
Requirement already satisfied: pyyaml<7.0,>=5.0 in /home/codespace/.local/lib/python3.14/site-packages (from gradio==4.44.0->-r requirements.txt (line 1)) (6.0.3)
Collecting ruff>=0.2.2 (from gradio==4.44.0->-r requirements.txt (line 1))
  Using cached ruff-0.17.7-py3-none-manylinux2014_x86_64.manylinux_2_17_x86_64.whl.metadata (20 kB)
Requirement already satisfied: semantic-version~=2.0 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from gradio==4.44.0->-r requirements.txt (line 1)) (2.10.0)
Collecting tomlkit==0.12.0 (from gradio==4.44.0->-r requirements.txt (line 1))
  Using cached tomlkit-0.12.0-py3-none-any.whl.metadata (2.7 kB)
Requirement already satisfied: typer<1.0,>=0.12 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from gradio==4.44.0->-r requirements.txt (line 1)) (0.29.3)
Requirement already satisfied: typing-extensions~=4.0 in /home/codespace/.local/lib/python3.14/site-packages (from gradio==4.44.0->-r requirements.txt (line 1)) (4.16.0)
Requirement already satisfied: urllib3~=2.0 in /home/codespace/.local/lib/python3.14/site-packages (from gradio==4.44.0->-r requirements.txt (line 1)) (2.8.0)
Requirement already satisfied: uvicorn>=0.14.0 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from gradio==4.44.0->-r requirements.txt (line 1)) (0.56.0)
Collecting av<13,>=11.0 (from faster-whisper==1.0.3->-r requirements.txt (line 2))
  Using cached av-12.3.0.tar.gz (3.8 MB)
  Installing build dependencies ... done
  Getting requirements to build wheel ... error
  error: subprocess-exited-with-error
  
  × Getting requirements to build wheel did not run successfully.
  │ exit code: 1
  ╰─> [11 lines of output]
      Package libavformat was not found in the pkg-config search path.
      Perhaps you should add the directory containing `libavformat.pc'
      to the PKG_CONFIG_PATH environment variable
      Package 'libavformat', required by 'virtual:world', not found
      Package 'libavcodec', required by 'virtual:world', not found
      Package 'libavdevice', required by 'virtual:world', not found
      Package 'libavutil', required by 'virtual:world', not found
      Package 'libavfilter', required by 'virtual:world', not found
      Package 'libswscale', required by 'virtual:world', not found
      Package 'libswresample', required by 'virtual:world', not found
      pkg-config could not find libraries ['avformat', 'avcodec', 'avdevice', 'avutil', 'avfilter', 'swscale', 'swresample']
      [end of output]
  
  note: This error originates from a subprocess, and is likely not a problem with pip.
ERROR: Failed to build 'av' when getting requirements to build wheel
@datascienceds005-ML ➜ /workspaces/-Video-to-Transcript (main) $ pip show gradio
WARNING: Package(s) not found: gradio
@datascienceds005-ML ➜ /workspaces/-Video-to-Transcript (main) $ python app.py
Traceback (most recent call last):
  File "/workspaces/-Video-to-Transcript/app.py", line 144, in <module>
    with gr.Blocks(title="Video to Transcript") as demo:
         ^^^^^^^^^
AttributeError: module 'gradio' has no attribute 'Blocks'
@datascienceds005-ML ➜ /workspaces/-Video-to-Transcript (main) $ sudo apt-get update && sudo apt-get install -y python3-dev pkg-config libavformat-dev libavcodec-dev libavdevice-dev libavutil-dev libswscale-dev libswresample-dev libavfilter-dev
Hit:1 https://packages.microsoft.com/repos/microsoft-ubuntu-noble-prod noble InRelease
Get:2 http://security.ubuntu.com/ubuntu noble-security InRelease [126 kB]               
Hit:3 http://archive.ubuntu.com/ubuntu noble InRelease                                  
Get:4 http://archive.ubuntu.com/ubuntu noble-updates InRelease [126 kB]                
Get:5 http://security.ubuntu.com/ubuntu noble-security/main amd64 Packages [1613 kB]
Hit:6 http://archive.ubuntu.com/ubuntu noble-backports InRelease  
Get:7 http://archive.ubuntu.com/ubuntu noble-updates/main amd64 Packages [1915 kB]
Get:8 http://security.ubuntu.com/ubuntu noble-security/universe amd64 Packages [1634 kB]
Get:9 http://archive.ubuntu.com/ubuntu noble-updates/universe amd64 Packages [2233 kB]
Fetched 7647 kB in 4s (2045 kB/s)                        
Reading package lists... Done
Reading package lists... Done
Building dependency tree... Done
Reading state information... Done
python3-dev is already the newest version (3.12.3-0ubuntu2.1).
pkg-config is already the newest version (1.8.1-2build1).
The following additional packages will be installed:
  libpostproc-dev
The following NEW packages will be installed:
  libavcodec-dev libavdevice-dev libavfilter-dev libavformat-dev libavutil-dev libpostproc-dev libswresample-dev libswscale-dev
0 upgraded, 8 newly installed, 0 to remove and 111 not upgraded.
Need to get 11.2 MB of archives.
After this operation, 43.1 MB of additional disk space will be used.
Get:1 http://archive.ubuntu.com/ubuntu noble/universe amd64 libavutil-dev amd64 7:6.1.1-3ubuntu5 [547 kB]
Get:2 http://archive.ubuntu.com/ubuntu noble/universe amd64 libswresample-dev amd64 7:6.1.1-3ubuntu5 [79.7 kB]
Get:3 http://archive.ubuntu.com/ubuntu noble/universe amd64 libavcodec-dev amd64 7:6.1.1-3ubuntu5 [6504 kB]
Get:4 http://archive.ubuntu.com/ubuntu noble/universe amd64 libavformat-dev amd64 7:6.1.1-3ubuntu5 [1398 kB]
Get:5 http://archive.ubuntu.com/ubuntu noble/universe amd64 libpostproc-dev amd64 7:6.1.1-3ubuntu5 [50.3 kB]
Get:6 http://archive.ubuntu.com/ubuntu noble/universe amd64 libswscale-dev amd64 7:6.1.1-3ubuntu5 [224 kB]
Get:7 http://archive.ubuntu.com/ubuntu noble/universe amd64 libavfilter-dev amd64 7:6.1.1-3ubuntu5 [2265 kB]
Get:8 http://archive.ubuntu.com/ubuntu noble/universe amd64 libavdevice-dev amd64 7:6.1.1-3ubuntu5 [94.6 kB]
Fetched 11.2 MB in 3s (4087 kB/s)          
Selecting previously unselected package libavutil-dev:amd64.
(Reading database ... 61669 files and directories currently installed.)
Preparing to unpack .../0-libavutil-dev_7%3a6.1.1-3ubuntu5_amd64.deb ...
Unpacking libavutil-dev:amd64 (7:6.1.1-3ubuntu5) ...
Selecting previously unselected package libswresample-dev:amd64.
Preparing to unpack .../1-libswresample-dev_7%3a6.1.1-3ubuntu5_amd64.deb ...
Unpacking libswresample-dev:amd64 (7:6.1.1-3ubuntu5) ...
Selecting previously unselected package libavcodec-dev:amd64.
Preparing to unpack .../2-libavcodec-dev_7%3a6.1.1-3ubuntu5_amd64.deb ...
Unpacking libavcodec-dev:amd64 (7:6.1.1-3ubuntu5) ...
Selecting previously unselected package libavformat-dev:amd64.
Preparing to unpack .../3-libavformat-dev_7%3a6.1.1-3ubuntu5_amd64.deb ...
Unpacking libavformat-dev:amd64 (7:6.1.1-3ubuntu5) ...
Selecting previously unselected package libpostproc-dev:amd64.
Preparing to unpack .../4-libpostproc-dev_7%3a6.1.1-3ubuntu5_amd64.deb ...
Unpacking libpostproc-dev:amd64 (7:6.1.1-3ubuntu5) ...
Selecting previously unselected package libswscale-dev:amd64.
Preparing to unpack .../5-libswscale-dev_7%3a6.1.1-3ubuntu5_amd64.deb ...
Unpacking libswscale-dev:amd64 (7:6.1.1-3ubuntu5) ...
Selecting previously unselected package libavfilter-dev:amd64.
Preparing to unpack .../6-libavfilter-dev_7%3a6.1.1-3ubuntu5_amd64.deb ...
Unpacking libavfilter-dev:amd64 (7:6.1.1-3ubuntu5) ...
Selecting previously unselected package libavdevice-dev:amd64.
Preparing to unpack .../7-libavdevice-dev_7%3a6.1.1-3ubuntu5_amd64.deb ...
Unpacking libavdevice-dev:amd64 (7:6.1.1-3ubuntu5) ...
Setting up libavutil-dev:amd64 (7:6.1.1-3ubuntu5) ...
Setting up libswresample-dev:amd64 (7:6.1.1-3ubuntu5) ...
Setting up libavcodec-dev:amd64 (7:6.1.1-3ubuntu5) ...
Setting up libpostproc-dev:amd64 (7:6.1.1-3ubuntu5) ...
Setting up libavformat-dev:amd64 (7:6.1.1-3ubuntu5) ...
Setting up libswscale-dev:amd64 (7:6.1.1-3ubuntu5) ...
Setting up libavfilter-dev:amd64 (7:6.1.1-3ubuntu5) ...
Setting up libavdevice-dev:amd64 (7:6.1.1-3ubuntu5) ...
@datascienceds005-ML ➜ /workspaces/-Video-to-Transcript (main) $ python -m pip install -r requirements.txt
Collecting gradio==4.44.0 (from -r requirements.txt (line 1))
  Using cached gradio-4.44.0-py3-none-any.whl.metadata (15 kB)
Collecting faster-whisper==1.0.3 (from -r requirements.txt (line 2))
  Using cached faster_whisper-1.0.3-py3-none-any.whl.metadata (15 kB)
Collecting aiofiles<24.0,>=22.0 (from gradio==4.44.0->-r requirements.txt (line 1))
  Using cached aiofiles-23.2.1-py3-none-any.whl.metadata (9.7 kB)
Requirement already satisfied: anyio<5.0,>=3.0 in /home/codespace/.local/lib/python3.14/site-packages (from gradio==4.44.0->-r requirements.txt (line 1)) (4.15.1)
Requirement already satisfied: fastapi<1.0 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from gradio==4.44.0->-r requirements.txt (line 1)) (0.167.0)
Collecting ffmpy (from gradio==4.44.0->-r requirements.txt (line 1))
  Using cached ffmpy-1.0.0-py3-none-any.whl.metadata (3.0 kB)
Collecting gradio-client==1.3.0 (from gradio==4.44.0->-r requirements.txt (line 1))
  Using cached gradio_client-1.3.0-py3-none-any.whl.metadata (7.1 kB)
Requirement already satisfied: httpx>=0.24.1 in /home/codespace/.local/lib/python3.14/site-packages (from gradio==4.44.0->-r requirements.txt (line 1)) (0.28.1)
Requirement already satisfied: huggingface-hub>=0.19.3 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from gradio==4.44.0->-r requirements.txt (line 1)) (2.7.0)
Collecting importlib-resources<7.0,>=1.3 (from gradio==4.44.0->-r requirements.txt (line 1))
  Using cached importlib_resources-6.5.2-py3-none-any.whl.metadata (3.9 kB)
Requirement already satisfied: jinja2<4.0 in /home/codespace/.local/lib/python3.14/site-packages (from gradio==4.44.0->-r requirements.txt (line 1)) (3.1.6)
Collecting markupsafe~=2.0 (from gradio==4.44.0->-r requirements.txt (line 1))
  Using cached MarkupSafe-2.1.5.tar.gz (19 kB)
  Installing build dependencies ... done
  Getting requirements to build wheel ... done
  Preparing metadata (pyproject.toml) ... done
Collecting matplotlib~=3.0 (from gradio==4.44.0->-r requirements.txt (line 1))
  Using cached matplotlib-3.11.2-cp314-cp314-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl.metadata (80 kB)
Requirement already satisfied: numpy<3.0,>=1.0 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from gradio==4.44.0->-r requirements.txt (line 1)) (2.5.5)
Requirement already satisfied: orjson~=3.0 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from gradio==4.44.0->-r requirements.txt (line 1)) (3.13.0)
Requirement already satisfied: packaging in /home/codespace/.local/lib/python3.14/site-packages (from gradio==4.44.0->-r requirements.txt (line 1)) (26.3)
Collecting pandas<3.0,>=1.0 (from gradio==4.44.0->-r requirements.txt (line 1))
  Using cached pandas-2.3.3-cp314-cp314-manylinux_2_24_x86_64.manylinux_2_28_x86_64.whl.metadata (91 kB)
Collecting pillow<11.0,>=8.0 (from gradio==4.44.0->-r requirements.txt (line 1))
  Using cached pillow-10.4.0.tar.gz (46.6 MB)
  Installing build dependencies ... done
  Getting requirements to build wheel ... done
  Preparing metadata (pyproject.toml) ... done
Requirement already satisfied: pydantic>=2.0 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from gradio==4.44.0->-r requirements.txt (line 1)) (2.14.4)
Requirement already satisfied: pydub in /usr/local/python/3.14.2/lib/python3.14/site-packages (from gradio==4.44.0->-r requirements.txt (line 1)) (0.25.1)
Requirement already satisfied: python-multipart>=0.0.9 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from gradio==4.44.0->-r requirements.txt (line 1)) (0.0.34)
Requirement already satisfied: pyyaml<7.0,>=5.0 in /home/codespace/.local/lib/python3.14/site-packages (from gradio==4.44.0->-r requirements.txt (line 1)) (6.0.3)
Collecting ruff>=0.2.2 (from gradio==4.44.0->-r requirements.txt (line 1))
  Using cached ruff-0.17.7-py3-none-manylinux2014_x86_64.manylinux_2_17_x86_64.whl.metadata (20 kB)
Requirement already satisfied: semantic-version~=2.0 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from gradio==4.44.0->-r requirements.txt (line 1)) (2.10.0)
Collecting tomlkit==0.12.0 (from gradio==4.44.0->-r requirements.txt (line 1))
  Using cached tomlkit-0.12.0-py3-none-any.whl.metadata (2.7 kB)
Requirement already satisfied: typer<1.0,>=0.12 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from gradio==4.44.0->-r requirements.txt (line 1)) (0.29.3)
Requirement already satisfied: typing-extensions~=4.0 in /home/codespace/.local/lib/python3.14/site-packages (from gradio==4.44.0->-r requirements.txt (line 1)) (4.16.0)
Requirement already satisfied: urllib3~=2.0 in /home/codespace/.local/lib/python3.14/site-packages (from gradio==4.44.0->-r requirements.txt (line 1)) (2.8.0)
Requirement already satisfied: uvicorn>=0.14.0 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from gradio==4.44.0->-r requirements.txt (line 1)) (0.56.0)
Collecting av<13,>=11.0 (from faster-whisper==1.0.3->-r requirements.txt (line 2))
  Using cached av-12.3.0.tar.gz (3.8 MB)
  Installing build dependencies ... done
  Getting requirements to build wheel ... done
  Preparing metadata (pyproject.toml) ... done
Requirement already satisfied: ctranslate2<5,>=4.0 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from faster-whisper==1.0.3->-r requirements.txt (line 2)) (4.9.2)
Requirement already satisfied: tokenizers<1,>=0.13 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from faster-whisper==1.0.3->-r requirements.txt (line 2)) (0.23.3)
Requirement already satisfied: onnxruntime<2,>=1.14 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from faster-whisper==1.0.3->-r requirements.txt (line 2)) (1.32.0)
Requirement already satisfied: fsspec in /usr/local/python/3.14.2/lib/python3.14/site-packages (from gradio-client==1.3.0->gradio==4.44.0->-r requirements.txt (line 1)) (2026.9.0)
Collecting websockets<13.0,>=10.0 (from gradio-client==1.3.0->gradio==4.44.0->-r requirements.txt (line 1))
  Downloading websockets-12.0-py3-none-any.whl.metadata (6.6 kB)
Requirement already satisfied: idna>=2.8 in /home/codespace/.local/lib/python3.14/site-packages (from anyio<5.0,>=3.0->gradio==4.44.0->-r requirements.txt (line 1)) (3.20)
Requirement already satisfied: starlette>=1.6.0 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from fastapi<1.0->gradio==4.44.0->-r requirements.txt (line 1)) (1.10.0)
Requirement already satisfied: typing-inspection>=0.4.2 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from fastapi<1.0->gradio==4.44.0->-r requirements.txt (line 1)) (0.4.5)
Requirement already satisfied: annotated-doc>=0.0.2 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from fastapi<1.0->gradio==4.44.0->-r requirements.txt (line 1)) (0.0.7)
Requirement already satisfied: opentelemetry-api>=1.44.0 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from fastapi<1.0->gradio==4.44.0->-r requirements.txt (line 1)) (1.46.1)
Collecting contourpy>=1.0.1 (from matplotlib~=3.0->gradio==4.44.0->-r requirements.txt (line 1))
  Downloading contourpy-1.4.0-cp314-cp314-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl.metadata (3.8 kB)
Collecting cycler>=0.10 (from matplotlib~=3.0->gradio==4.44.0->-r requirements.txt (line 1))
  Downloading cycler-0.12.1-py3-none-any.whl.metadata (3.8 kB)
Collecting fonttools>=4.28.2 (from matplotlib~=3.0->gradio==4.44.0->-r requirements.txt (line 1))
  Downloading fonttools-4.69.1-cp314-cp314-manylinux2014_x86_64.manylinux_2_17_x86_64.whl.metadata (147 kB)
Collecting kiwisolver>=1.3.1 (from matplotlib~=3.0->gradio==4.44.0->-r requirements.txt (line 1))
  Downloading kiwisolver-1.5.1-cp314-cp314-manylinux2014_x86_64.manylinux_2_17_x86_64.whl.metadata (5.2 kB)
Collecting pyparsing>=3 (from matplotlib~=3.0->gradio==4.44.0->-r requirements.txt (line 1))
  Downloading pyparsing-3.3.3-py3-none-any.whl.metadata (5.9 kB)
Requirement already satisfied: python-dateutil>=2.7 in /home/codespace/.local/lib/python3.14/site-packages (from matplotlib~=3.0->gradio==4.44.0->-r requirements.txt (line 1)) (3.0.0)
Requirement already satisfied: flatbuffers in /usr/local/python/3.14.2/lib/python3.14/site-packages (from onnxruntime<2,>=1.14->faster-whisper==1.0.3->-r requirements.txt (line 2)) (25.12.19)
Requirement already satisfied: protobuf>=4.25.8 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from onnxruntime<2,>=1.14->faster-whisper==1.0.3->-r requirements.txt (line 2)) (7.37.0)
Requirement already satisfied: pytz>=2020.1 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from pandas<3.0,>=1.0->gradio==4.44.0->-r requirements.txt (line 1)) (2026.6)
Requirement already satisfied: tzdata>=2022.7 in /home/codespace/.local/lib/python3.14/site-packages (from pandas<3.0,>=1.0->gradio==4.44.0->-r requirements.txt (line 1)) (2026.6)
Requirement already satisfied: click<9.0.0,>=8.4.2 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from huggingface-hub>=0.19.3->gradio==4.44.0->-r requirements.txt (line 1)) (8.5.1)
Requirement already satisfied: filelock>=3.10.0 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from huggingface-hub>=0.19.3->gradio==4.44.0->-r requirements.txt (line 1)) (4.4.2)
Requirement already satisfied: hf-xet<2.0.0,>=1.8.0 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from huggingface-hub>=0.19.3->gradio==4.44.0->-r requirements.txt (line 1)) (1.8.2)
Requirement already satisfied: httpx2<3,>=2.0.0 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from huggingface-hub>=0.19.3->gradio==4.44.0->-r requirements.txt (line 1)) (2.18.1)
Requirement already satisfied: tqdm>=4.42.1 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from huggingface-hub>=0.19.3->gradio==4.44.0->-r requirements.txt (line 1)) (4.70.1)
Requirement already satisfied: httpcore2==2.18.1 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from httpx2<3,>=2.0.0->huggingface-hub>=0.19.3->gradio==4.44.0->-r requirements.txt (line 1)) (2.18.1)
Requirement already satisfied: truststore>=0.10 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from httpx2<3,>=2.0.0->huggingface-hub>=0.19.3->gradio==4.44.0->-r requirements.txt (line 1)) (0.10.5)
Requirement already satisfied: h11>=0.16 in /home/codespace/.local/lib/python3.14/site-packages (from httpcore2==2.18.1->httpx2<3,>=2.0.0->huggingface-hub>=0.19.3->gradio==4.44.0->-r requirements.txt (line 1)) (0.16.0)
Requirement already satisfied: shellingham>=1.3.0 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from typer<1.0,>=0.12->gradio==4.44.0->-r requirements.txt (line 1)) (1.5.4)
Requirement already satisfied: rich>=13.8.0 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from typer<1.0,>=0.12->gradio==4.44.0->-r requirements.txt (line 1)) (15.0.0)
Requirement already satisfied: certifi in /home/codespace/.local/lib/python3.14/site-packages (from httpx>=0.24.1->gradio==4.44.0->-r requirements.txt (line 1)) (2026.10.23)
Requirement already satisfied: httpcore==1.* in /home/codespace/.local/lib/python3.14/site-packages (from httpx>=0.24.1->gradio==4.44.0->-r requirements.txt (line 1)) (1.0.9)
Requirement already satisfied: annotated-types>=0.6.0 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from pydantic>=2.0->gradio==4.44.0->-r requirements.txt (line 1)) (0.8.0)
Requirement already satisfied: pydantic-core==2.50.5 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from pydantic>=2.0->gradio==4.44.0->-r requirements.txt (line 1)) (2.50.5)
Requirement already satisfied: six>=1.6 in /home/codespace/.local/lib/python3.14/site-packages (from python-dateutil>=2.7->matplotlib~=3.0->gradio==4.44.0->-r requirements.txt (line 1)) (1.17.0)
Requirement already satisfied: markdown-it-py>=2.2.0 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from rich>=13.8.0->typer<1.0,>=0.12->gradio==4.44.0->-r requirements.txt (line 1)) (4.3.0)
Requirement already satisfied: pygments<3.0.0,>=2.13.0 in /home/codespace/.local/lib/python3.14/site-packages (from rich>=13.8.0->typer<1.0,>=0.12->gradio==4.44.0->-r requirements.txt (line 1)) (2.21.0)
Requirement already satisfied: mdurl~=0.1 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from markdown-it-py>=2.2.0->rich>=13.8.0->typer<1.0,>=0.12->gradio==4.44.0->-r requirements.txt (line 1)) (0.1.2)
Downloading gradio-4.44.0-py3-none-any.whl (18.1 MB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 18.1/18.1 MB 2.7 MB/s  0:00:06
Downloading faster_whisper-1.0.3-py3-none-any.whl (2.0 MB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 2.0/2.0 MB 4.8 MB/s  0:00:00
Downloading gradio_client-1.3.0-py3-none-any.whl (318 kB)
Downloading tomlkit-0.12.0-py3-none-any.whl (37 kB)
Downloading aiofiles-23.2.1-py3-none-any.whl (15 kB)
Downloading importlib_resources-6.5.2-py3-none-any.whl (37 kB)
Downloading matplotlib-3.11.2-cp314-cp314-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl (11.0 MB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 11.0/11.0 MB 36.5 MB/s  0:00:00
Downloading pandas-2.3.3-cp314-cp314-manylinux_2_24_x86_64.manylinux_2_28_x86_64.whl (12.3 MB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 12.3/12.3 MB 38.0 MB/s  0:00:00
Downloading websockets-12.0-py3-none-any.whl (118 kB)
Downloading contourpy-1.4.0-cp314-cp314-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl (384 kB)
Downloading cycler-0.12.1-py3-none-any.whl (8.3 kB)
Downloading fonttools-4.69.1-cp314-cp314-manylinux2014_x86_64.manylinux_2_17_x86_64.whl (6.6 MB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 6.6/6.6 MB 36.5 MB/s  0:00:00
Downloading kiwisolver-1.5.1-cp314-cp314-manylinux2014_x86_64.manylinux_2_17_x86_64.whl (1.5 MB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 1.5/1.5 MB 23.9 MB/s  0:00:00
Downloading pyparsing-3.3.3-py3-none-any.whl (126 kB)
Downloading ruff-0.17.7-py3-none-manylinux2014_x86_64.manylinux_2_17_x86_64.whl (10.7 MB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 10.7/10.7 MB 39.3 MB/s  0:00:00
Downloading ffmpy-1.0.0-py3-none-any.whl (5.6 kB)
Building wheels for collected packages: av, markupsafe, pillow
  Building wheel for av (pyproject.toml) ... done
  Created wheel for av: filename=av-12.3.0-cp314-cp314-linux_x86_64.whl size=11484094 sha256=499c0bfa105ff60deb00a5128729d0709ef823b55327c41eb4eb71425bda2fd5
  Stored in directory: /home/codespace/.cache/pip/wheels/72/6e/bf/5043b037807bfdd5f5d5c3d1cfb27e1d0b9d881ae207300874
  Building wheel for markupsafe (pyproject.toml) ... done
  Created wheel for markupsafe: filename=markupsafe-2.1.5-cp314-cp314-linux_x86_64.whl size=29201 sha256=45be6a0248b14256d7cf042db070798378e6923473a5352d28348b1b0ba4df19
  Stored in directory: /home/codespace/.cache/pip/wheels/13/4a/2f/7d02f720498c547d1ebf5d2d39140674e9be655075f548a863
  Building wheel for pillow (pyproject.toml) ... error
  error: subprocess-exited-with-error
  
  × Building wheel for pillow (pyproject.toml) did not run successfully.
  │ exit code: 1
  ╰─> [243 lines of output]
      running bdist_wheel
      running build
      running build_py
      creating build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/WalImageFile.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/PdfImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/DdsImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ImageChops.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/_tkinter_finder.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ImagePalette.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/Jpeg2KImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/__init__.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/PngImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/FliImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/JpegImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/MpoImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/GbrImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ImageCms.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/_version.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/Hdf5StubImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/features.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/BmpImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/_deprecate.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/FontFile.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/JpegPresets.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/CurImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ImageQt.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/SgiImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ImageSequence.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/GimpGradientFile.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ImageMode.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/QoiImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/IcoImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/PcfFontFile.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/XVThumbImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/Image.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ImageOps.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/PalmImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/PsdImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/PdfParser.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/IptcImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ImageFont.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ImageWin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/PpmImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/MpegImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/TarIO.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/TgaImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/McIdasImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ImageFilter.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/GimpPaletteFile.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/FpxImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ImageFile.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/__main__.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ImageTransform.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/PSDraw.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/FtexImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/GifImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/_binary.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ImageEnhance.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ImageMath.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ImageGrab.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/MspImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/PixarImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/IcnsImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/PaletteFile.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/PyAccess.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/MicImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ImageColor.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/BufrStubImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ContainerIO.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/EpsImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ImageShow.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ImageMorph.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/PcdImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/XpmImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/DcxImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ImageStat.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/WmfImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/TiffImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/TiffTags.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/SunImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ExifTags.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/SpiderImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/GribStubImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/_typing.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/FitsImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ImageDraw2.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/WebPImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ImtImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/report.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/_util.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ImageTk.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/XbmImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/PcxImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ImagePath.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ImageDraw.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/BlpImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/GdImageFile.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ImImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/BdfFontFile.py -> build/lib.linux-x86_64-cpython-314/PIL
      running egg_info
      writing src/pillow.egg-info/PKG-INFO
      writing dependency_links to src/pillow.egg-info/dependency_links.txt
      writing requirements to src/pillow.egg-info/requires.txt
      writing top-level names to src/pillow.egg-info/top_level.txt
      reading manifest file 'src/pillow.egg-info/SOURCES.txt'
      reading manifest template 'MANIFEST.in'
      warning: no files found matching '*.c'
      warning: no files found matching '*.h'
      warning: no files found matching '*.sh'
      warning: no files found matching '*.txt'
      warning: no files found matching '.flake8'
      warning: no previously-included files found matching '.appveyor.yml'
      warning: no previously-included files found matching '.clang-format'
      warning: no previously-included files found matching '.coveragerc'
      warning: no previously-included files found matching '.editorconfig'
      warning: no previously-included files found matching '.readthedocs.yml'
      warning: no previously-included files found matching 'codecov.yml'
      warning: no previously-included files found matching 'renovate.json'
      warning: no previously-included files matching '.git*' found anywhere in distribution
      warning: no previously-included files matching '*.so' found anywhere in distribution
      no previously-included directories found matching '.ci'
      no previously-included directories found matching 'wheels'
      adding license file 'LICENSE'
      writing manifest file 'src/pillow.egg-info/SOURCES.txt'
      copying src/PIL/_imaging.pyi -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/_imagingcms.pyi -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/_imagingft.pyi -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/_imagingmath.pyi -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/_imagingmorph.pyi -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/_webp.pyi -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/py.typed -> build/lib.linux-x86_64-cpython-314/PIL
      running build_ext
      
      
      The headers or library files could not be found for jpeg,
      a required dependency when compiling Pillow from source.
      
      Please see the install instructions at:
         https://pillow.readthedocs.io/en/latest/installation/basic-installation.html
      
      Traceback (most recent call last):
        File "<string>", line 1012, in <module>
        File "/tmp/pip-build-env-9vh0jmlv/overlay/lib/python3.14/site-packages/setuptools/__init__.py", line 117, in setup
          return distutils.core.setup(**attrs)  # type: ignore[return-value]
                 ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^
        File "/tmp/pip-build-env-9vh0jmlv/overlay/lib/python3.14/site-packages/setuptools/_distutils/core.py", line 168, in setup
          return run_commands(dist)
        File "/tmp/pip-build-env-9vh0jmlv/overlay/lib/python3.14/site-packages/setuptools/_distutils/core.py", line 184, in run_commands
          dist.run_commands()
          ~~~~~~~~~~~~~~~~~^^
        File "/tmp/pip-build-env-9vh0jmlv/overlay/lib/python3.14/site-packages/setuptools/_distutils/dist.py", line 1028, in run_commands
          self.run_command(cmd)
          ~~~~~~~~~~~~~~~~^^^^^
        File "/tmp/pip-build-env-9vh0jmlv/overlay/lib/python3.14/site-packages/setuptools/dist.py", line 1106, in run_command
          super().run_command(command)
          ~~~~~~~~~~~~~~~~~~~^^^^^^^^^
        File "/tmp/pip-build-env-9vh0jmlv/overlay/lib/python3.14/site-packages/setuptools/_distutils/dist.py", line 1047, in run_command
          cmd_obj.run()
          ~~~~~~~~~~~^^
        File "/tmp/pip-build-env-9vh0jmlv/overlay/lib/python3.14/site-packages/setuptools/command/bdist_wheel.py", line 454, in run
          self.run_command("build")
          ~~~~~~~~~~~~~~~~^^^^^^^^^
        File "/tmp/pip-build-env-9vh0jmlv/overlay/lib/python3.14/site-packages/setuptools/_distutils/cmd.py", line 342, in run_command
          self.distribution.run_command(command)
          ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^
        File "/tmp/pip-build-env-9vh0jmlv/overlay/lib/python3.14/site-packages/setuptools/dist.py", line 1106, in run_command
          super().run_command(command)
          ~~~~~~~~~~~~~~~~~~~^^^^^^^^^
        File "/tmp/pip-build-env-9vh0jmlv/overlay/lib/python3.14/site-packages/setuptools/_distutils/dist.py", line 1047, in run_command
          cmd_obj.run()
          ~~~~~~~~~~~^^
        File "/tmp/pip-build-env-9vh0jmlv/overlay/lib/python3.14/site-packages/setuptools/_distutils/command/build.py", line 137, in run
          self.run_command(cmd_name)
          ~~~~~~~~~~~~~~~~^^^^^^^^^^
        File "/tmp/pip-build-env-9vh0jmlv/overlay/lib/python3.14/site-packages/setuptools/_distutils/cmd.py", line 342, in run_command
          self.distribution.run_command(command)
          ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^
        File "/tmp/pip-build-env-9vh0jmlv/overlay/lib/python3.14/site-packages/setuptools/dist.py", line 1106, in run_command
          super().run_command(command)
          ~~~~~~~~~~~~~~~~~~~^^^^^^^^^
        File "/tmp/pip-build-env-9vh0jmlv/overlay/lib/python3.14/site-packages/setuptools/_distutils/dist.py", line 1047, in run_command
          cmd_obj.run()
          ~~~~~~~~~~~^^
        File "/tmp/pip-build-env-9vh0jmlv/overlay/lib/python3.14/site-packages/setuptools/command/build_ext.py", line 108, in run
          _build_ext.run(self)
          ~~~~~~~~~~~~~~^^^^^^
        File "/tmp/pip-build-env-9vh0jmlv/overlay/lib/python3.14/site-packages/setuptools/_distutils/command/build_ext.py", line 382, in run
          self.build_extensions()
          ~~~~~~~~~~~~~~~~~~~~~^^
        File "<string>", line 829, in build_extensions
      RequiredDependencyException: jpeg
      
      During handling of the above exception, another exception occurred:
      
      Traceback (most recent call last):
        File "/usr/local/python/3.14.2/lib/python3.14/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 406, in <module>
          main()
          ~~~~^^
        File "/usr/local/python/3.14.2/lib/python3.14/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 381, in main
          json_out["return_val"] = hook(**hook_input["kwargs"])
                                   ~~~~^^^^^^^^^^^^^^^^^^^^^^^^
        File "/usr/local/python/3.14.2/lib/python3.14/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 286, in build_wheel
          return _build_backend().build_wheel(
                 ~~~~~~~~~~~~~~~~~~~~~~~~~~~~^
              wheel_directory, config_settings, metadata_directory
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
          )
          ^
        File "/tmp/pip-install-cyyuhfgv/pillow_43671753a38a408a918d8e9c77eea780/_custom_build/backend.py", line 26, in build_wheel
          return super().build_wheel(wheel_directory, config_settings, metadata_directory)
                 ~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        File "/tmp/pip-build-env-9vh0jmlv/overlay/lib/python3.14/site-packages/setuptools/build_meta.py", line 441, in build_wheel
          return _build(['bdist_wheel', '--dist-info-dir', str(metadata_directory)])
        File "/tmp/pip-build-env-9vh0jmlv/overlay/lib/python3.14/site-packages/setuptools/build_meta.py", line 429, in _build
          return self._build_with_temp_dir(
                 ~~~~~~~~~~~~~~~~~~~~~~~~~^
              cmd,
              ^^^^
          ...<3 lines>...
              self._arbitrary_args(config_settings),
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
          )
          ^
        File "/tmp/pip-build-env-9vh0jmlv/overlay/lib/python3.14/site-packages/setuptools/build_meta.py", line 410, in _build_with_temp_dir
          self.run_setup()
          ~~~~~~~~~~~~~~^^
        File "/tmp/pip-install-cyyuhfgv/pillow_43671753a38a408a918d8e9c77eea780/_custom_build/backend.py", line 20, in run_setup
          return super().run_setup(setup_script)
                 ~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^
        File "/tmp/pip-build-env-9vh0jmlv/overlay/lib/python3.14/site-packages/setuptools/build_meta.py", line 317, in run_setup
          exec(code, locals())  # noqa: S102 # exec is intentional here
          ~~~~^^^^^^^^^^^^^^^^
        File "<string>", line 1028, in <module>
      RequiredDependencyException:
      
      The headers or library files could not be found for jpeg,
      a required dependency when compiling Pillow from source.
      
      Please see the install instructions at:
         https://pillow.readthedocs.io/en/latest/installation/basic-installation.html
      
      
      [end of output]
  
  note: This error originates from a subprocess, and is likely not a problem with pip.
  ERROR: Failed building wheel for pillow
Successfully built av markupsafe
Failed to build pillow
error: failed-wheel-build-for-install

× Failed to build installable wheels for some pyproject.toml based projects
╰─> pillow
@datascienceds005-ML ➜ /workspaces/-Video-to-Transcript (main) $ python -m pip install --prefer-binary "av>=12,<13"
Collecting av<13,>=12
  Using cached av-12.3.0-cp314-cp314-linux_x86_64.whl
Installing collected packages: av
  Attempting uninstall: av
    Found existing installation: av 19.0.2
    Uninstalling av-19.0.2:
      Successfully uninstalled av-19.0.2
Successfully installed av-12.3.0
@datascienceds005-ML ➜ /workspaces/-Video-to-Transcript (main) $ pip show gradio
WARNING: Package(s) not found: gradio
@datascienceds005-ML ➜ /workspaces/-Video-to-Transcript (main) $ python -m pip install -r requirements.txt
Collecting gradio==4.44.0 (from -r requirements.txt (line 1))
  Using cached gradio-4.44.0-py3-none-any.whl.metadata (15 kB)
Collecting faster-whisper==1.0.3 (from -r requirements.txt (line 2))
  Using cached faster_whisper-1.0.3-py3-none-any.whl.metadata (15 kB)
Collecting aiofiles<24.0,>=22.0 (from gradio==4.44.0->-r requirements.txt (line 1))
  Using cached aiofiles-23.2.1-py3-none-any.whl.metadata (9.7 kB)
Requirement already satisfied: anyio<5.0,>=3.0 in /home/codespace/.local/lib/python3.14/site-packages (from gradio==4.44.0->-r requirements.txt (line 1)) (4.15.1)
Requirement already satisfied: fastapi<1.0 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from gradio==4.44.0->-r requirements.txt (line 1)) (0.167.0)
Collecting ffmpy (from gradio==4.44.0->-r requirements.txt (line 1))
  Using cached ffmpy-1.0.0-py3-none-any.whl.metadata (3.0 kB)
Collecting gradio-client==1.3.0 (from gradio==4.44.0->-r requirements.txt (line 1))
  Using cached gradio_client-1.3.0-py3-none-any.whl.metadata (7.1 kB)
Requirement already satisfied: httpx>=0.24.1 in /home/codespace/.local/lib/python3.14/site-packages (from gradio==4.44.0->-r requirements.txt (line 1)) (0.28.1)
Requirement already satisfied: huggingface-hub>=0.19.3 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from gradio==4.44.0->-r requirements.txt (line 1)) (2.7.0)
Collecting importlib-resources<7.0,>=1.3 (from gradio==4.44.0->-r requirements.txt (line 1))
  Using cached importlib_resources-6.5.2-py3-none-any.whl.metadata (3.9 kB)
Requirement already satisfied: jinja2<4.0 in /home/codespace/.local/lib/python3.14/site-packages (from gradio==4.44.0->-r requirements.txt (line 1)) (3.1.6)
Collecting markupsafe~=2.0 (from gradio==4.44.0->-r requirements.txt (line 1))
  Using cached markupsafe-2.1.5-cp314-cp314-linux_x86_64.whl
Collecting matplotlib~=3.0 (from gradio==4.44.0->-r requirements.txt (line 1))
  Using cached matplotlib-3.11.2-cp314-cp314-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl.metadata (80 kB)
Requirement already satisfied: numpy<3.0,>=1.0 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from gradio==4.44.0->-r requirements.txt (line 1)) (2.5.5)
Requirement already satisfied: orjson~=3.0 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from gradio==4.44.0->-r requirements.txt (line 1)) (3.13.0)
Requirement already satisfied: packaging in /home/codespace/.local/lib/python3.14/site-packages (from gradio==4.44.0->-r requirements.txt (line 1)) (26.3)
Collecting pandas<3.0,>=1.0 (from gradio==4.44.0->-r requirements.txt (line 1))
  Using cached pandas-2.3.3-cp314-cp314-manylinux_2_24_x86_64.manylinux_2_28_x86_64.whl.metadata (91 kB)
Collecting pillow<11.0,>=8.0 (from gradio==4.44.0->-r requirements.txt (line 1))
  Using cached pillow-10.4.0.tar.gz (46.6 MB)
  Installing build dependencies ... done
  Getting requirements to build wheel ... done
  Preparing metadata (pyproject.toml) ... done
Requirement already satisfied: pydantic>=2.0 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from gradio==4.44.0->-r requirements.txt (line 1)) (2.14.4)
Requirement already satisfied: pydub in /usr/local/python/3.14.2/lib/python3.14/site-packages (from gradio==4.44.0->-r requirements.txt (line 1)) (0.25.1)
Requirement already satisfied: python-multipart>=0.0.9 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from gradio==4.44.0->-r requirements.txt (line 1)) (0.0.34)
Requirement already satisfied: pyyaml<7.0,>=5.0 in /home/codespace/.local/lib/python3.14/site-packages (from gradio==4.44.0->-r requirements.txt (line 1)) (6.0.3)
Collecting ruff>=0.2.2 (from gradio==4.44.0->-r requirements.txt (line 1))
  Using cached ruff-0.17.7-py3-none-manylinux2014_x86_64.manylinux_2_17_x86_64.whl.metadata (20 kB)
Requirement already satisfied: semantic-version~=2.0 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from gradio==4.44.0->-r requirements.txt (line 1)) (2.10.0)
Collecting tomlkit==0.12.0 (from gradio==4.44.0->-r requirements.txt (line 1))
  Using cached tomlkit-0.12.0-py3-none-any.whl.metadata (2.7 kB)
Requirement already satisfied: typer<1.0,>=0.12 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from gradio==4.44.0->-r requirements.txt (line 1)) (0.29.3)
Requirement already satisfied: typing-extensions~=4.0 in /home/codespace/.local/lib/python3.14/site-packages (from gradio==4.44.0->-r requirements.txt (line 1)) (4.16.0)
Requirement already satisfied: urllib3~=2.0 in /home/codespace/.local/lib/python3.14/site-packages (from gradio==4.44.0->-r requirements.txt (line 1)) (2.8.0)
Requirement already satisfied: uvicorn>=0.14.0 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from gradio==4.44.0->-r requirements.txt (line 1)) (0.56.0)
Requirement already satisfied: av<13,>=11.0 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from faster-whisper==1.0.3->-r requirements.txt (line 2)) (12.3.0)
Requirement already satisfied: ctranslate2<5,>=4.0 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from faster-whisper==1.0.3->-r requirements.txt (line 2)) (4.9.2)
Requirement already satisfied: tokenizers<1,>=0.13 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from faster-whisper==1.0.3->-r requirements.txt (line 2)) (0.23.3)
Requirement already satisfied: onnxruntime<2,>=1.14 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from faster-whisper==1.0.3->-r requirements.txt (line 2)) (1.32.0)
Requirement already satisfied: fsspec in /usr/local/python/3.14.2/lib/python3.14/site-packages (from gradio-client==1.3.0->gradio==4.44.0->-r requirements.txt (line 1)) (2026.9.0)
Collecting websockets<13.0,>=10.0 (from gradio-client==1.3.0->gradio==4.44.0->-r requirements.txt (line 1))
  Using cached websockets-12.0-py3-none-any.whl.metadata (6.6 kB)
Requirement already satisfied: idna>=2.8 in /home/codespace/.local/lib/python3.14/site-packages (from anyio<5.0,>=3.0->gradio==4.44.0->-r requirements.txt (line 1)) (3.20)
Requirement already satisfied: starlette>=1.6.0 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from fastapi<1.0->gradio==4.44.0->-r requirements.txt (line 1)) (1.10.0)
Requirement already satisfied: typing-inspection>=0.4.2 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from fastapi<1.0->gradio==4.44.0->-r requirements.txt (line 1)) (0.4.5)
Requirement already satisfied: annotated-doc>=0.0.2 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from fastapi<1.0->gradio==4.44.0->-r requirements.txt (line 1)) (0.0.7)
Requirement already satisfied: opentelemetry-api>=1.44.0 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from fastapi<1.0->gradio==4.44.0->-r requirements.txt (line 1)) (1.46.1)
Collecting contourpy>=1.0.1 (from matplotlib~=3.0->gradio==4.44.0->-r requirements.txt (line 1))
  Using cached contourpy-1.4.0-cp314-cp314-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl.metadata (3.8 kB)
Collecting cycler>=0.10 (from matplotlib~=3.0->gradio==4.44.0->-r requirements.txt (line 1))
  Using cached cycler-0.12.1-py3-none-any.whl.metadata (3.8 kB)
Collecting fonttools>=4.28.2 (from matplotlib~=3.0->gradio==4.44.0->-r requirements.txt (line 1))
  Using cached fonttools-4.69.1-cp314-cp314-manylinux2014_x86_64.manylinux_2_17_x86_64.whl.metadata (147 kB)
Collecting kiwisolver>=1.3.1 (from matplotlib~=3.0->gradio==4.44.0->-r requirements.txt (line 1))
  Using cached kiwisolver-1.5.1-cp314-cp314-manylinux2014_x86_64.manylinux_2_17_x86_64.whl.metadata (5.2 kB)
Collecting pyparsing>=3 (from matplotlib~=3.0->gradio==4.44.0->-r requirements.txt (line 1))
  Using cached pyparsing-3.3.3-py3-none-any.whl.metadata (5.9 kB)
Requirement already satisfied: python-dateutil>=2.7 in /home/codespace/.local/lib/python3.14/site-packages (from matplotlib~=3.0->gradio==4.44.0->-r requirements.txt (line 1)) (3.0.0)
Requirement already satisfied: flatbuffers in /usr/local/python/3.14.2/lib/python3.14/site-packages (from onnxruntime<2,>=1.14->faster-whisper==1.0.3->-r requirements.txt (line 2)) (25.12.19)
Requirement already satisfied: protobuf>=4.25.8 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from onnxruntime<2,>=1.14->faster-whisper==1.0.3->-r requirements.txt (line 2)) (7.37.0)
Requirement already satisfied: pytz>=2020.1 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from pandas<3.0,>=1.0->gradio==4.44.0->-r requirements.txt (line 1)) (2026.6)
Requirement already satisfied: tzdata>=2022.7 in /home/codespace/.local/lib/python3.14/site-packages (from pandas<3.0,>=1.0->gradio==4.44.0->-r requirements.txt (line 1)) (2026.6)
Requirement already satisfied: click<9.0.0,>=8.4.2 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from huggingface-hub>=0.19.3->gradio==4.44.0->-r requirements.txt (line 1)) (8.5.1)
Requirement already satisfied: filelock>=3.10.0 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from huggingface-hub>=0.19.3->gradio==4.44.0->-r requirements.txt (line 1)) (4.4.2)
Requirement already satisfied: hf-xet<2.0.0,>=1.8.0 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from huggingface-hub>=0.19.3->gradio==4.44.0->-r requirements.txt (line 1)) (1.8.2)
Requirement already satisfied: httpx2<3,>=2.0.0 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from huggingface-hub>=0.19.3->gradio==4.44.0->-r requirements.txt (line 1)) (2.18.1)
Requirement already satisfied: tqdm>=4.42.1 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from huggingface-hub>=0.19.3->gradio==4.44.0->-r requirements.txt (line 1)) (4.70.1)
Requirement already satisfied: httpcore2==2.18.1 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from httpx2<3,>=2.0.0->huggingface-hub>=0.19.3->gradio==4.44.0->-r requirements.txt (line 1)) (2.18.1)
Requirement already satisfied: truststore>=0.10 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from httpx2<3,>=2.0.0->huggingface-hub>=0.19.3->gradio==4.44.0->-r requirements.txt (line 1)) (0.10.5)
Requirement already satisfied: h11>=0.16 in /home/codespace/.local/lib/python3.14/site-packages (from httpcore2==2.18.1->httpx2<3,>=2.0.0->huggingface-hub>=0.19.3->gradio==4.44.0->-r requirements.txt (line 1)) (0.16.0)
Requirement already satisfied: shellingham>=1.3.0 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from typer<1.0,>=0.12->gradio==4.44.0->-r requirements.txt (line 1)) (1.5.4)
Requirement already satisfied: rich>=13.8.0 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from typer<1.0,>=0.12->gradio==4.44.0->-r requirements.txt (line 1)) (15.0.0)
Requirement already satisfied: certifi in /home/codespace/.local/lib/python3.14/site-packages (from httpx>=0.24.1->gradio==4.44.0->-r requirements.txt (line 1)) (2026.10.23)
Requirement already satisfied: httpcore==1.* in /home/codespace/.local/lib/python3.14/site-packages (from httpx>=0.24.1->gradio==4.44.0->-r requirements.txt (line 1)) (1.0.9)
Requirement already satisfied: annotated-types>=0.6.0 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from pydantic>=2.0->gradio==4.44.0->-r requirements.txt (line 1)) (0.8.0)
Requirement already satisfied: pydantic-core==2.50.5 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from pydantic>=2.0->gradio==4.44.0->-r requirements.txt (line 1)) (2.50.5)
Requirement already satisfied: six>=1.6 in /home/codespace/.local/lib/python3.14/site-packages (from python-dateutil>=2.7->matplotlib~=3.0->gradio==4.44.0->-r requirements.txt (line 1)) (1.17.0)
Requirement already satisfied: markdown-it-py>=2.2.0 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from rich>=13.8.0->typer<1.0,>=0.12->gradio==4.44.0->-r requirements.txt (line 1)) (4.3.0)
Requirement already satisfied: pygments<3.0.0,>=2.13.0 in /home/codespace/.local/lib/python3.14/site-packages (from rich>=13.8.0->typer<1.0,>=0.12->gradio==4.44.0->-r requirements.txt (line 1)) (2.21.0)
Requirement already satisfied: mdurl~=0.1 in /usr/local/python/3.14.2/lib/python3.14/site-packages (from markdown-it-py>=2.2.0->rich>=13.8.0->typer<1.0,>=0.12->gradio==4.44.0->-r requirements.txt (line 1)) (0.1.2)
Using cached gradio-4.44.0-py3-none-any.whl (18.1 MB)
Using cached faster_whisper-1.0.3-py3-none-any.whl (2.0 MB)
Using cached gradio_client-1.3.0-py3-none-any.whl (318 kB)
Using cached tomlkit-0.12.0-py3-none-any.whl (37 kB)
Using cached aiofiles-23.2.1-py3-none-any.whl (15 kB)
Using cached importlib_resources-6.5.2-py3-none-any.whl (37 kB)
Using cached matplotlib-3.11.2-cp314-cp314-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl (11.0 MB)
Using cached pandas-2.3.3-cp314-cp314-manylinux_2_24_x86_64.manylinux_2_28_x86_64.whl (12.3 MB)
Using cached websockets-12.0-py3-none-any.whl (118 kB)
Using cached contourpy-1.4.0-cp314-cp314-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl (384 kB)
Using cached cycler-0.12.1-py3-none-any.whl (8.3 kB)
Using cached fonttools-4.69.1-cp314-cp314-manylinux2014_x86_64.manylinux_2_17_x86_64.whl (6.6 MB)
Using cached kiwisolver-1.5.1-cp314-cp314-manylinux2014_x86_64.manylinux_2_17_x86_64.whl (1.5 MB)
Using cached pyparsing-3.3.3-py3-none-any.whl (126 kB)
Using cached ruff-0.17.7-py3-none-manylinux2014_x86_64.manylinux_2_17_x86_64.whl (10.7 MB)
Using cached ffmpy-1.0.0-py3-none-any.whl (5.6 kB)
Building wheels for collected packages: pillow
  Building wheel for pillow (pyproject.toml) ... error
  error: subprocess-exited-with-error
  
  × Building wheel for pillow (pyproject.toml) did not run successfully.
  │ exit code: 1
  ╰─> [243 lines of output]
      running bdist_wheel
      running build
      running build_py
      creating build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/WalImageFile.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/PdfImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/DdsImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ImageChops.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/_tkinter_finder.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ImagePalette.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/Jpeg2KImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/__init__.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/PngImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/FliImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/JpegImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/MpoImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/GbrImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ImageCms.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/_version.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/Hdf5StubImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/features.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/BmpImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/_deprecate.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/FontFile.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/JpegPresets.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/CurImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ImageQt.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/SgiImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ImageSequence.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/GimpGradientFile.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ImageMode.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/QoiImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/IcoImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/PcfFontFile.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/XVThumbImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/Image.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ImageOps.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/PalmImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/PsdImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/PdfParser.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/IptcImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ImageFont.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ImageWin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/PpmImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/MpegImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/TarIO.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/TgaImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/McIdasImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ImageFilter.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/GimpPaletteFile.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/FpxImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ImageFile.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/__main__.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ImageTransform.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/PSDraw.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/FtexImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/GifImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/_binary.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ImageEnhance.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ImageMath.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ImageGrab.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/MspImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/PixarImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/IcnsImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/PaletteFile.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/PyAccess.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/MicImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ImageColor.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/BufrStubImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ContainerIO.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/EpsImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ImageShow.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ImageMorph.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/PcdImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/XpmImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/DcxImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ImageStat.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/WmfImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/TiffImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/TiffTags.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/SunImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ExifTags.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/SpiderImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/GribStubImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/_typing.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/FitsImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ImageDraw2.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/WebPImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ImtImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/report.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/_util.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ImageTk.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/XbmImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/PcxImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ImagePath.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ImageDraw.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/BlpImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/GdImageFile.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/ImImagePlugin.py -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/BdfFontFile.py -> build/lib.linux-x86_64-cpython-314/PIL
      running egg_info
      writing src/pillow.egg-info/PKG-INFO
      writing dependency_links to src/pillow.egg-info/dependency_links.txt
      writing requirements to src/pillow.egg-info/requires.txt
      writing top-level names to src/pillow.egg-info/top_level.txt
      reading manifest file 'src/pillow.egg-info/SOURCES.txt'
      reading manifest template 'MANIFEST.in'
      warning: no files found matching '*.c'
      warning: no files found matching '*.h'
      warning: no files found matching '*.sh'
      warning: no files found matching '*.txt'
      warning: no files found matching '.flake8'
      warning: no previously-included files found matching '.appveyor.yml'
      warning: no previously-included files found matching '.clang-format'
      warning: no previously-included files found matching '.coveragerc'
      warning: no previously-included files found matching '.editorconfig'
      warning: no previously-included files found matching '.readthedocs.yml'
      warning: no previously-included files found matching 'codecov.yml'
      warning: no previously-included files found matching 'renovate.json'
      warning: no previously-included files matching '.git*' found anywhere in distribution
      warning: no previously-included files matching '*.so' found anywhere in distribution
      no previously-included directories found matching '.ci'
      no previously-included directories found matching 'wheels'
      adding license file 'LICENSE'
      writing manifest file 'src/pillow.egg-info/SOURCES.txt'
      copying src/PIL/_imaging.pyi -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/_imagingcms.pyi -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/_imagingft.pyi -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/_imagingmath.pyi -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/_imagingmorph.pyi -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/_webp.pyi -> build/lib.linux-x86_64-cpython-314/PIL
      copying src/PIL/py.typed -> build/lib.linux-x86_64-cpython-314/PIL
      running build_ext
      
      
      The headers or library files could not be found for jpeg,
      a required dependency when compiling Pillow from source.
      
      Please see the install instructions at:
         https://pillow.readthedocs.io/en/latest/installation/basic-installation.html
      
      Traceback (most recent call last):
        File "<string>", line 1012, in <module>
        File "/tmp/pip-build-env-n75bcqpf/overlay/lib/python3.14/site-packages/setuptools/__init__.py", line 117, in setup
          return distutils.core.setup(**attrs)  # type: ignore[return-value]
                 ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^
        File "/tmp/pip-build-env-n75bcqpf/overlay/lib/python3.14/site-packages/setuptools/_distutils/core.py", line 168, in setup
          return run_commands(dist)
        File "/tmp/pip-build-env-n75bcqpf/overlay/lib/python3.14/site-packages/setuptools/_distutils/core.py", line 184, in run_commands
          dist.run_commands()
          ~~~~~~~~~~~~~~~~~^^
        File "/tmp/pip-build-env-n75bcqpf/overlay/lib/python3.14/site-packages/setuptools/_distutils/dist.py", line 1028, in run_commands
          self.run_command(cmd)
          ~~~~~~~~~~~~~~~~^^^^^
        File "/tmp/pip-build-env-n75bcqpf/overlay/lib/python3.14/site-packages/setuptools/dist.py", line 1106, in run_command
          super().run_command(command)
          ~~~~~~~~~~~~~~~~~~~^^^^^^^^^
        File "/tmp/pip-build-env-n75bcqpf/overlay/lib/python3.14/site-packages/setuptools/_distutils/dist.py", line 1047, in run_command
          cmd_obj.run()
          ~~~~~~~~~~~^^
        File "/tmp/pip-build-env-n75bcqpf/overlay/lib/python3.14/site-packages/setuptools/command/bdist_wheel.py", line 454, in run
          self.run_command("build")
          ~~~~~~~~~~~~~~~~^^^^^^^^^
        File "/tmp/pip-build-env-n75bcqpf/overlay/lib/python3.14/site-packages/setuptools/_distutils/cmd.py", line 342, in run_command
          self.distribution.run_command(command)
          ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^
        File "/tmp/pip-build-env-n75bcqpf/overlay/lib/python3.14/site-packages/setuptools/dist.py", line 1106, in run_command
          super().run_command(command)
          ~~~~~~~~~~~~~~~~~~~^^^^^^^^^
        File "/tmp/pip-build-env-n75bcqpf/overlay/lib/python3.14/site-packages/setuptools/_distutils/dist.py", line 1047, in run_command
          cmd_obj.run()
          ~~~~~~~~~~~^^
        File "/tmp/pip-build-env-n75bcqpf/overlay/lib/python3.14/site-packages/setuptools/_distutils/command/build.py", line 137, in run
          self.run_command(cmd_name)
          ~~~~~~~~~~~~~~~~^^^^^^^^^^
        File "/tmp/pip-build-env-n75bcqpf/overlay/lib/python3.14/site-packages/setuptools/_distutils/cmd.py", line 342, in run_command
          self.distribution.run_command(command)
          ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^
        File "/tmp/pip-build-env-n75bcqpf/overlay/lib/python3.14/site-packages/setuptools/dist.py", line 1106, in run_command
          super().run_command(command)
          ~~~~~~~~~~~~~~~~~~~^^^^^^^^^
        File "/tmp/pip-build-env-n75bcqpf/overlay/lib/python3.14/site-packages/setuptools/_distutils/dist.py", line 1047, in run_command
          cmd_obj.run()
          ~~~~~~~~~~~^^
        File "/tmp/pip-build-env-n75bcqpf/overlay/lib/python3.14/site-packages/setuptools/command/build_ext.py", line 108, in run
          _build_ext.run(self)
          ~~~~~~~~~~~~~~^^^^^^
        File "/tmp/pip-build-env-n75bcqpf/overlay/lib/python3.14/site-packages/setuptools/_distutils/command/build_ext.py", line 382, in run
          self.build_extensions()
          ~~~~~~~~~~~~~~~~~~~~~^^
        File "<string>", line 829, in build_extensions
      RequiredDependencyException: jpeg
      
      During handling of the above exception, another exception occurred:
      
      Traceback (most recent call last):
        File "/usr/local/python/3.14.2/lib/python3.14/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 406, in <module>
          main()
          ~~~~^^
        File "/usr/local/python/3.14.2/lib/python3.14/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 381, in main
          json_out["return_val"] = hook(**hook_input["kwargs"])
                                   ~~~~^^^^^^^^^^^^^^^^^^^^^^^^
        File "/usr/local/python/3.14.2/lib/python3.14/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 286, in build_wheel
          return _build_backend().build_wheel(
                 ~~~~~~~~~~~~~~~~~~~~~~~~~~~~^
              wheel_directory, config_settings, metadata_directory
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
          )
          ^
        File "/tmp/pip-install-xr3b_g46/pillow_d459645f80514b4ea3f3e84cfb918ad1/_custom_build/backend.py", line 26, in build_wheel
          return super().build_wheel(wheel_directory, config_settings, metadata_directory)
                 ~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        File "/tmp/pip-build-env-n75bcqpf/overlay/lib/python3.14/site-packages/setuptools/build_meta.py", line 441, in build_wheel
          return _build(['bdist_wheel', '--dist-info-dir', str(metadata_directory)])
        File "/tmp/pip-build-env-n75bcqpf/overlay/lib/python3.14/site-packages/setuptools/build_meta.py", line 429, in _build
          return self._build_with_temp_dir(
                 ~~~~~~~~~~~~~~~~~~~~~~~~~^
              cmd,
              ^^^^
          ...<3 lines>...
              self._arbitrary_args(config_settings),
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
          )
          ^
        File "/tmp/pip-build-env-n75bcqpf/overlay/lib/python3.14/site-packages/setuptools/build_meta.py", line 410, in _build_with_temp_dir
          self.run_setup()
          ~~~~~~~~~~~~~~^^
        File "/tmp/pip-install-xr3b_g46/pillow_d459645f80514b4ea3f3e84cfb918ad1/_custom_build/backend.py", line 20, in run_setup
          return super().run_setup(setup_script)
                 ~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^
        File "/tmp/pip-build-env-n75bcqpf/overlay/lib/python3.14/site-packages/setuptools/build_meta.py", line 317, in run_setup
          exec(code, locals())  # noqa: S102 # exec is intentional here
          ~~~~^^^^^^^^^^^^^^^^
        File "<string>", line 1028, in <module>
      RequiredDependencyException:
      
      The headers or library files could not be found for jpeg,
      a required dependency when compiling Pillow from source.
      
      Please see the install instructions at:
         https://pillow.readthedocs.io/en/latest/installation/basic-installation.html
      
      
      [end of output]
  
  note: This error originates from a subprocess, and is likely not a problem with pip.
  ERROR: Failed building wheel for pillow
Failed to build pillow
error: failed-wheel-build-for-install

× Failed to build installable wheels for some pyproject.toml based projects
╰─> pillow
@datascienceds005-ML ➜ /workspaces/-Video-to-Transcript (main) $ 
