status is-interactive; or return
# Session colours
set -g fish_color_normal 343B39
set -g fish_color_command 386358
set -g fish_color_param 343B39
set -g fish_color_quote 386358
set -g fish_color_redirection 336482
set -g fish_color_operator 805477
set -g fish_color_error 993E36
set -g fish_color_comment 636760
set -g fish_color_escape 805D34
set -g fish_color_end 805D34
set -g fish_color_keyword 805477
set -g fish_color_autosuggestion 636760
set -g fish_color_cwd 386358
set -g fish_color_selection --background=D5E3DB
function fish_prompt
    set -l last_status $status
    set_color 386358
    printf '%s' (prompt_pwd)
    set_color 805D34
    fish_git_prompt ' (%s)'
    if test $last_status -ne 0
        set_color 993E36
        printf ' [exit %s]' $last_status
    end
    printf '\n❯ '
    set_color normal
end
