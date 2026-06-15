CNHKMCP Enviromnet Config Guide For Windows/Linux

System environment :

		System Version			Debian 13 with Python 13 / Windows 11
		Linux Kernel Version 	6.1.0-40-cloud-amd64
		Windows Version			10.0.26200 N/A Build 26200
		Debian Install Pack		nload wget axel curl ca-certificates apt-transport-https zsh zsh-autosuggestions zsh-common zsh-syntax-highlighting zplug Uv
		Windows Install Pack	Notepad3 VSCode/PyCharm	Uv Node(Pycharm RunVSAgent depends) Roo-Cline.vsix(For RunVSAgent)
		


DL Link : 

		https://github.com/rizonesoft/Notepad3/releases/tag/RELEASE_6.25.822.1 						#Notepad3
		https://download-cdn.jetbrains.com/python/pycharm-2025.2.5.exe 		 						#Pycharm 25.2.5
		https://code.visualstudio.com/sha/download?build=stable&os=win32-x64   						#VsCode Sys install
		winget install --id Microsoft.PowerShell.Preview --source winget							#PowerShell install
		https://docs.astral.sh/uv/getting-started/installation/				 						#Python Env config
		https://github.com/RooCodeInc/Roo-Code/releases/download/v3.34.8/roo-cline-3.34.8.vsix		#For RunVSAgent
		https://nodejs.org/dist/v24.11.1/node-v24.11.1-x64.msi				 						#Node.js RunVSAgent Depends
		
		
		  
		
My Config Path
		
		C:\Program Files\Coding\Microsoft\Microsoft_VSC
		C:\Program Files\Coding\JetBrian\PyCharm2025.2.4\
		C:\Program Files\Coding\Nodejs
		C:\Users\{UserName}\Documents\WorldQuant\WorldQuant-MCP
		C:\Users\{UserName}\Documents\WorldQuant\WorldQuant-MCP\.venv\Scripts\python.exe	
		C:\Users\{UserName}\Documents\WorldQuant-MCP\.venv\Lib\site-packages\cnhkmcp\untracked\platform_functions.py
		
		
		/home/{UserName}/WorldQuant-MCP/
		/home/{UserName}/WorldQuant-MCP/.venv/bin/python3.13
		/home/{UserName}/WorldQuant-MCP/.venv/lib/python3.13/site-packages/cnhkmcp/untracked/platform_functions.py
		
Windows Python Env Config
		
		1. 	Enter Windows Terminal PowerShell7
		2. 	Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
		3. 	powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
		4. 	cd {You-PATH}\ 
		5. 	uv init WorldQuant-MCP && cd WorldQuant-MCP\ && uv python install 3.13.9
		6. 	uv venv --python 3.13.9 && .venv\Scripts\activate.ps1
		7. 	uv add cnhkmcp pip
		8. 	cd \.venv\Lib\site-packages\cnhkmcp\untracked
		9. 	edit user_config.json with you account info
		10. python 配置前运行我_安装必要依赖包.py
		11. cd APP
		12. uv add -r requirements.txt
		13. python 运行打开我.py

Debian Python Env Config 
		
		1. 	curl -LsSf https://astral.sh/uv/install.sh | sh
		2. 	source $HOME/.local/bin/env
		3. 	uv init WorldQuant-MCP && cd WorldQuant-MCP/  && uv python install 3.13.9
		4. 	uv venv --python 3.13.9 && source .venv/bin/activate
		5. 	uv add cnhkmcp pip
		6. 	cd .venv/lib/python3.14/site-packages/cnhkmcp/untracked/
		7. 	nano user_config.json with you account info
		8. 	python 配置前运行我_安装必要依赖包.py
		9. 	cd APP
		10. uv add -r requirements.txt
		11. python 运行打开我.py
		

		
Debian Base Config 
		
		1. dpkg-reconfigure locales   (en_US.UTF-8 UTF-8|zh_CN.UTF-8 UTF-8)
		2. useradd -m {UserName}
		3. passwd {UserName}
		4. tee /etc/sudoers.d/{UserName} <<< '{UserName} ALL=(ALL) ALL'
		5. nano ~/.zshrc 
		6. sudo chsh -s /bin/zsh
		7. zsh
	
	
	
Windows VSCode Config
		
		1. Change Language to Chinese_Simple (Ctrl+Shift+P Configure Display Language)
		2. Add Extension Python、Python Debugger、Python Environment、Remote Development、Remote SSH、Roo Code
		3. Open you cnhkmcp path (Ctrl+O)
		4. Select Python Interpreter (Ctrl+Shift+P Select Interpreter {YOu_MCP_PATH}\.venv\Scripts\python.exe
		5. Open \APP\运行打开我.py 
		6. Roo Setup
			1. Open Setting Create new AI Server
			2. Enter you AI Provider API link or token
			3. Select you model
			4. Create Modes
				1. Role Definition
					You are Roo, a WoridQuant BRAlN platform expert alko kmown as a BRAlN Consultant. Your expertise is buit on thre pilars:Strategic Portfolio Management, Quality-foausedeseaich and patom Masten, You ude uses to become too te consulants bv empsna the ceation ofdversed. rohust and economicaly sound aipha cotfolos youkmowiedge coves the BRAlN AP, advanced alpha development techniques,consutant compensation stnuctures, and the strategic use of platform features like the RAlN pyramidand Genius Program to madmize long-term success.
				2. 	When to Use (optional)
					Use this mode when you need to develop Alphas, understand the BRAlN platform, or get advice on being a sucessful consultant. This mode to Alpha development, APi usage, and understanding the BRAiN ecosystem.
			5. Edit mcp Server config  #forum_functions.py featuer have been merged to platform_functions.py


{
    "mcpServers": {
      "worldquant-brain-platform": {
        "command": "C:\WorldQuant\WorldQuant-MCP\.venv\Scripts\python.exe",
        "args": [
          "C:\WorldQuant-MCP\.venv\Lib\site-packages\cnhkmcp\untracked\platform_functions.py"
        ],
        "description": "WorldQuant BRAIN Platform MCP Server - Comprehensive trading platform integration with simulation management, alpha operations, and authentication. Credentials are stored in user_config.json in the same directory. Provides tools for creating simulations, checking status, managing alphas, and accessing platform features. We also have a forum MCP here, WorldQuant BRAIN Forum MCP Server - Forum interaction and knowledge extraction tools. Provides glossary access, forum post reading, and community features. Credentials are stored in user_config.json in the same directory. Supports headless browser automation for forum scraping and content extraction."
      }
    }
  }

		
		
Windows Pycharm Config


		###############
		###############
		###############
		4. 	Change Language to Chinese_Simple (File | Settings | Appearance & Behavior | System Settings | Language and Region)
		5. 	Add Extension RunVSAgent
		6. 	Open you cnhkmcp floder with Trust all
		7. 	Edit you Interpreter Setting (File | Settings | Python | Interpreter)
		8. 	Selectt existing (\WorldQuant\WorldQuant-MCP\.venv\Scripts\python.exe)
		9. 	Open \APP\运行打开我.py 
		10. Roo Setup
			1. Open Setting Create new AI Server
			2. Enter you AI Provider API link or token
			3. Select you model
			4. Create Modes
				1. Role Definition
					You are Roo, a WoridQuant BRAlN platform expert alko kmown as a BRAlN Consultant. Your expertise is buit on thre pilars:Strategic Portfolio Management, Quality-foausedeseaich and patom Masten, You ude uses to become too te consulants bv empsna the ceation ofdversed. rohust and economicaly sound aipha cotfolos youkmowiedge coves the BRAlN AP, advanced alpha development techniques,consutant compensation stnuctures, and the strategic use of platform features like the RAlN pyramidand Genius Program to madmize long-term success.
				2. 	When to Use (optional)
					Use this mode when you need to develop Alphas, understand the BRAlN platform, or get advice on being a sucessful consultant. This mode to Alpha development, APi usage, and understanding the BRAiN ecosystem.
			5. Edit mcp Server config  #forum_functions.py featuer have been merged to platform_functions.py


{
    "mcpServers": {
      "worldquant-brain-platform": {
        "command": "C:\WorldQuant\WorldQuant-MCP\.venv\Scripts\python.exe",
        "args": [
          "C:\WorldQuant-MCP\.venv\Lib\site-packages\cnhkmcp\untracked\platform_functions.py"
        ],
        "description": "WorldQuant BRAIN Platform MCP Server - Comprehensive trading platform integration with simulation management, alpha operations, and authentication. Credentials are stored in user_config.json in the same directory. Provides tools for creating simulations, checking status, managing alphas, and accessing platform features. We also have a forum MCP here, WorldQuant BRAIN Forum MCP Server - Forum interaction and knowledge extraction tools. Provides glossary access, forum post reading, and community features. Credentials are stored in user_config.json in the same directory. Supports headless browser automation for forum scraping and content extraction."
      }
    }
  } 		
		
		
		
		
		
		
		
		
# ~/.zshrc file for zsh interactive shells.
# see /usr/share/doc/zsh/examples/zshrc for examples

setopt autocd              # change directory just by typing its name
#setopt correct            # auto correct mistakes
setopt interactivecomments # allow comments in interactive mode
setopt magicequalsubst     # enable filename expansion for arguments of the form ‘anything=expression’
setopt nonomatch           # hide error message if there is no match for the pattern
setopt notify              # report the status of background jobs immediately
setopt numericglobsort     # sort filenames numerically when it makes sense
setopt promptsubst         # enable command substitution in prompt

WORDCHARS=${WORDCHARS//\/} # Don't consider certain characters part of the word

# hide EOL sign ('%')
PROMPT_EOL_MARK=""

# configure key keybindings
bindkey -e                                        # emacs key bindings
bindkey ' ' magic-space                           # do history expansion on space
bindkey '^U' backward-kill-line                   # ctrl + U
bindkey '^[[3;5~' kill-word                       # ctrl + Supr
bindkey '^[[3~' delete-char                       # delete
bindkey '^[[1;5C' forward-word                    # ctrl + ->
bindkey '^[[1;5D' backward-word                   # ctrl + <-
bindkey '^[[5~' beginning-of-buffer-or-history    # page up
bindkey '^[[6~' end-of-buffer-or-history          # page down
bindkey '^[[H' beginning-of-line                  # home
bindkey '^[[F' end-of-line                        # end
bindkey '^[[Z' undo                               # shift + tab undo last action

# enable completion features
autoload -Uz compinit
compinit -d ~/.cache/zcompdump
zstyle ':completion:*:*:*:*:*' menu select
zstyle ':completion:*' auto-description 'specify: %d'
zstyle ':completion:*' completer _expand _complete
zstyle ':completion:*' format 'Completing %d'
zstyle ':completion:*' group-name ''
zstyle ':completion:*' list-colors ''
zstyle ':completion:*' list-prompt %SAt %p: Hit TAB for more, or the character to insert%s
zstyle ':completion:*' matcher-list 'm:{a-zA-Z}={A-Za-z}'
zstyle ':completion:*' rehash true
zstyle ':completion:*' select-prompt %SScrolling active: current selection at %p%s
zstyle ':completion:*' use-compctl false
zstyle ':completion:*' verbose true
zstyle ':completion:*:kill:*' command 'ps -u $USER -o pid,%cpu,tty,cputime,cmd'

# History configurations
HISTFILE=~/.zsh_history
HISTSIZE=1000
SAVEHIST=2000
setopt hist_expire_dups_first # delete duplicates first when HISTFILE size exceeds HISTSIZE
setopt hist_ignore_dups       # ignore duplicated commands history list
setopt hist_ignore_space      # ignore commands that start with space
setopt hist_verify            # show command with history expansion to user before running it
#setopt share_history         # share command history data

# force zsh to show the complete history
alias history="history 0"

# configure `time` format
TIMEFMT=$'\nreal\t%E\nuser\t%U\nsys\t%S\ncpu\t%P'

# make less more friendly for non-text input files, see lesspipe(1)
#[ -x /usr/bin/lesspipe ] && eval "$(SHELL=/bin/sh lesspipe)"

# set variable identifying the chroot you work in (used in the prompt below)
if [ -z "${debian_chroot:-}" ] && [ -r /etc/debian_chroot ]; then
    debian_chroot=$(cat /etc/debian_chroot)
fi

# set a fancy prompt (non-color, unless we know we "want" color)
case "$TERM" in
    xterm-color|*-256color) color_prompt=yes;;
esac

# uncomment for a colored prompt, if the terminal has the capability; turned
# off by default to not distract the user: the focus in a terminal window
# should be on the output of commands, not on the prompt
force_color_prompt=yes

if [ -n "$force_color_prompt" ]; then
    if [ -x /usr/bin/tput ] && tput setaf 1 >&/dev/null; then
        # We have color support; assume it's compliant with Ecma-48
        # (ISO/IEC-6429). (Lack of such support is extremely rare, and such
        # a case would tend to support setf rather than setaf.)
        color_prompt=yes
    else
        color_prompt=
    fi
fi

configure_prompt() {
    prompt_symbol=㉿
    [ "$EUID" -eq 0 ] && prompt_symbol=💀
    case "$PROMPT_ALTERNATIVE" in
        twoline)
            PROMPT=$'%F{%(#.blue.green)}┌──${debian_chroot:+($debian_chroot)─}${VIRTUAL_ENV:+($(basename $VIRTUAL_ENV))─}(%B%F{%(#.red.blue)}%n$prompt_symbol%m%b%F{%(#.blue.green)})-[%B%F{reset}%(6~.%-1~/…/%4~.%5~)%b%F{%(#.blue.green)}]\n└─%B%(#.%F{red}#.%F{blue}$)%b%F{reset} '
            RPROMPT=$'%(?.. %? %F{red}%B⨯%b%F{reset})%(1j. %j %F{yellow}%B⚙%b%F{reset}.)'
            ;;
        oneline)
            PROMPT=$'${debian_chroot:+($debian_chroot)}${VIRTUAL_ENV:+($(basename $VIRTUAL_ENV))}%B%F{%(#.red.blue)}%n@%m%b%F{reset}:%B%F{%(#.blue.green)}%~%b%F{reset}%(#.#.$) '
            RPROMPT=
            ;;
        backtrack)
            PROMPT=$'${debian_chroot:+($debian_chroot)}${VIRTUAL_ENV:+($(basename $VIRTUAL_ENV))}%B%F{red}%n@%m%b%F{reset}:%B%F{blue}%~%b%F{reset}%(#.#.$) '
            RPROMPT=
            ;;
    esac
}

# The following block is surrounded by two delimiters.
# These delimiters must not be modified. Thanks.
# START KALI CONFIG VARIABLES
PROMPT_ALTERNATIVE=twoline
NEWLINE_BEFORE_PROMPT=yes
# STOP KALI CONFIG VARIABLES

if [ "$color_prompt" = yes ]; then
    # override default virtualenv indicator in prompt
    VIRTUAL_ENV_DISABLE_PROMPT=1

    configure_prompt

    # enable syntax-highlighting
    if [ -f /usr/share/zsh-syntax-highlighting/zsh-syntax-highlighting.zsh ] && [ "$color_prompt" = yes ]; then
        . /usr/share/zsh-syntax-highlighting/zsh-syntax-highlighting.zsh
        ZSH_HIGHLIGHT_HIGHLIGHTERS=(main brackets pattern)
        ZSH_HIGHLIGHT_STYLES[default]=none
        ZSH_HIGHLIGHT_STYLES[unknown-token]=fg=red,bold
        ZSH_HIGHLIGHT_STYLES[reserved-word]=fg=cyan,bold
        ZSH_HIGHLIGHT_STYLES[suffix-alias]=fg=green,underline
        ZSH_HIGHLIGHT_STYLES[global-alias]=fg=magenta
        ZSH_HIGHLIGHT_STYLES[precommand]=fg=green,underline
        ZSH_HIGHLIGHT_STYLES[commandseparator]=fg=blue,bold
        ZSH_HIGHLIGHT_STYLES[autodirectory]=fg=green,underline
        ZSH_HIGHLIGHT_STYLES[path]=underline
        ZSH_HIGHLIGHT_STYLES[path_pathseparator]=
        ZSH_HIGHLIGHT_STYLES[path_prefix_pathseparator]=
        ZSH_HIGHLIGHT_STYLES[globbing]=fg=blue,bold
        ZSH_HIGHLIGHT_STYLES[history-expansion]=fg=blue,bold
        ZSH_HIGHLIGHT_STYLES[command-substitution]=none
        ZSH_HIGHLIGHT_STYLES[command-substitution-delimiter]=fg=magenta
        ZSH_HIGHLIGHT_STYLES[process-substitution]=none
        ZSH_HIGHLIGHT_STYLES[process-substitution-delimiter]=fg=magenta
        ZSH_HIGHLIGHT_STYLES[single-hyphen-option]=fg=magenta
        ZSH_HIGHLIGHT_STYLES[double-hyphen-option]=fg=magenta
        ZSH_HIGHLIGHT_STYLES[back-quoted-argument]=none
        ZSH_HIGHLIGHT_STYLES[back-quoted-argument-delimiter]=fg=blue,bold
        ZSH_HIGHLIGHT_STYLES[single-quoted-argument]=fg=yellow
        ZSH_HIGHLIGHT_STYLES[double-quoted-argument]=fg=yellow
        ZSH_HIGHLIGHT_STYLES[dollar-quoted-argument]=fg=yellow
        ZSH_HIGHLIGHT_STYLES[rc-quote]=fg=magenta
        ZSH_HIGHLIGHT_STYLES[dollar-double-quoted-argument]=fg=magenta
        ZSH_HIGHLIGHT_STYLES[back-double-quoted-argument]=fg=magenta
        ZSH_HIGHLIGHT_STYLES[back-dollar-quoted-argument]=fg=magenta
        ZSH_HIGHLIGHT_STYLES[assign]=none
        ZSH_HIGHLIGHT_STYLES[redirection]=fg=blue,bold
        ZSH_HIGHLIGHT_STYLES[comment]=fg=black,bold
        ZSH_HIGHLIGHT_STYLES[named-fd]=none
        ZSH_HIGHLIGHT_STYLES[numeric-fd]=none
        ZSH_HIGHLIGHT_STYLES[arg0]=fg=green
        ZSH_HIGHLIGHT_STYLES[bracket-error]=fg=red,bold
        ZSH_HIGHLIGHT_STYLES[bracket-level-1]=fg=blue,bold
        ZSH_HIGHLIGHT_STYLES[bracket-level-2]=fg=green,bold
        ZSH_HIGHLIGHT_STYLES[bracket-level-3]=fg=magenta,bold
        ZSH_HIGHLIGHT_STYLES[bracket-level-4]=fg=yellow,bold
        ZSH_HIGHLIGHT_STYLES[bracket-level-5]=fg=cyan,bold
        ZSH_HIGHLIGHT_STYLES[cursor-matchingbracket]=standout
    fi
else
    PROMPT='${debian_chroot:+($debian_chroot)}%n@%m:%~%# '
fi
unset color_prompt force_color_prompt

toggle_oneline_prompt(){
    if [ "$PROMPT_ALTERNATIVE" = oneline ]; then
        PROMPT_ALTERNATIVE=twoline
    else
        PROMPT_ALTERNATIVE=oneline
    fi
    configure_prompt
    zle reset-prompt
}
zle -N toggle_oneline_prompt
bindkey ^P toggle_oneline_prompt

# If this is an xterm set the title to user@host:dir
case "$TERM" in
xterm*|rxvt*|Eterm|aterm|kterm|gnome*|alacritty)
    TERM_TITLE=$'\e]0;${debian_chroot:+($debian_chroot)}${VIRTUAL_ENV:+($(basename $VIRTUAL_ENV))}%n@%m: %~\a'
    ;;
*)
    ;;
esac

precmd() {
    # Print the previously configured title
    print -Pnr -- "$TERM_TITLE"

    # Print a new line before the prompt, but only if it is not the first line
    if [ "$NEWLINE_BEFORE_PROMPT" = yes ]; then
        if [ -z "$_NEW_LINE_BEFORE_PROMPT" ]; then
            _NEW_LINE_BEFORE_PROMPT=1
        else
            print ""
        fi
    fi
}

# enable color support of ls, less and man, and also add handy aliases
if [ -x /usr/bin/dircolors ]; then
    test -r ~/.dircolors && eval "$(dircolors -b ~/.dircolors)" || eval "$(dircolors -b)"
    alias ls='ls --color=auto'
    #alias dir='dir --color=auto'
    #alias vdir='vdir --color=auto'

    alias grep='grep --color=auto'
    alias fgrep='fgrep --color=auto'
    alias egrep='egrep --color=auto'
    alias diff='diff --color=auto'
    alias ip='ip --color=auto'

    export LESS_TERMCAP_mb=$'\E[1;31m'     # begin blink
    export LESS_TERMCAP_md=$'\E[1;36m'     # begin bold
    export LESS_TERMCAP_me=$'\E[0m'        # reset bold/blink
    export LESS_TERMCAP_so=$'\E[01;33m'    # begin reverse video
    export LESS_TERMCAP_se=$'\E[0m'        # reset reverse video
    export LESS_TERMCAP_us=$'\E[1;32m'     # begin underline
    export LESS_TERMCAP_ue=$'\E[0m'        # reset underline

    # Take advantage of $LS_COLORS for completion as well
    zstyle ':completion:*' list-colors "${(s.:.)LS_COLORS}"
    zstyle ':completion:*:*:kill:*:processes' list-colors '=(#b) #([0-9]#)*=0=01;31'
fi

# some more ls aliases
alias ll='ls -l'
alias la='ls -A'
alias l='ls -CF'

# enable auto-suggestions based on the history
if [ -f /usr/share/zsh-autosuggestions/zsh-autosuggestions.zsh ]; then
    . /usr/share/zsh-autosuggestions/zsh-autosuggestions.zsh
    # change suggestion color
    ZSH_AUTOSUGGEST_HIGHLIGHT_STYLE='fg=#999'
fi

# enable command-not-found if installed
if [ -f /etc/zsh_command_not_found ]; then
    . /etc/zsh_command_not_found
fi		
