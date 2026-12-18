if [ "$#" -eq 0 ]; then
    printf "%s\n" "No arguments supplied"
else
    for arg do
        mkdir -p "ex$arg"
    done
fi