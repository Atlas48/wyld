# nushell environment
if ($env.PROCESS_PATH? | is-not-empty) {
  echo "script is designed to be sourced."
  return 1
}

let $root = pwd

def card [] {
	glob $"($root)/card/*/*.toml" | each {|f|
	  open $f | insert file $f | insert type ($f | path dirname | path basename)
	}
}
def write-card [] {
	each { |i|
		$i | reject type file | to toml | str replace -r '(?m)^content = "([^"].*)"$' 'content = """$1"""' | save -f $i.file
	}
}
alias cards=card
alias write-cards=write-card
