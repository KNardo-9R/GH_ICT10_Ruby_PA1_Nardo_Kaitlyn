from pyscript import display 

commarts = {'Anselm', 'Aquinas', 'Augustine', 'Descartes'}
glee = {'Descartes', 'Nietschize', 'Jung', 'Anselm'}

display(commarts | glee, target='output')
display(commarts & glee, target='output')
display(commarts - glee, target='output')
display(glee - commarts, target='output')
display(commarts ^ glee, target='output')
