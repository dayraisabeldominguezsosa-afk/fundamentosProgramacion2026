nombre="dayra"
ApellidoMaterno="sosa"
ApellidoPaterno="dominguez"
fechadenacimiento="2007-02-05"
sexo="m"
entidadfederativa="vz"
final="msya7"
curp=ApellidoPaterno[0:2]+ApellidoMaterno[0:1]+nombre[0:1]
curp=curp+fechadenacimiento[2:4]+fechadenacimiento[5:7]+fechadenacimiento[8:10]
curp=curp+sexo+entidadfederativa+final

print(curp)

