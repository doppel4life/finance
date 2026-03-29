{ pkgs ? import <nixpkgs>{} }:

pkgs.mkShell {
	#included pkgs
	buildInputs = [
		(pkgs.python3.withPackages (python-pkgs: [
            python-pkgs.numpy
            python-pkgs.yfinance
            python-pkgs.pandas
            python-pkgs.scipy

		]))
	];

	shellHook = ''
		echo "Basic python shell"
		python --version
		'';
}
