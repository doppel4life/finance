{ pkgs ? import <nixpkgs>{} }:

pkgs.mkShell {
	#included pkgs
	buildInputs = [
        pkgs.fish
        pkgs.tmux
		(pkgs.python3.withPackages (python-pkgs: [
            python-pkgs.numpy
            python-pkgs.yfinance
            python-pkgs.pandas
            python-pkgs.pyarrow
            python-pkgs.scipy
            python-pkgs.polars

		]))
	];

	shellHook = ''
		echo "Basic python shell"
        fish
		python --version
		'';
}
