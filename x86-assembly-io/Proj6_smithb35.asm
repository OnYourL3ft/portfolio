TITLE Designing Low Level I/O Procedures    (Proj6_smithb35.asm)

; Author: Brandon Smith
; Last Modified: 08/16/2024
; OSU email address: smithb35@oregonstate.edu
; Course number/section:   CS271 Section 400
; Project Number: Project 6     Due Date: 08/16/2024
; Description: This program takes 10 user entered numbers and reads them as strings. It then displays the numbers, calculates the sum,
;              and calculates the average of the numbers. Ths sum and average are displayed. All numbers displayed are converted from
;              ASCII to numeric value for calculations and then converted back to strings when printed. The program will validate that
;              the user entered string are within the maximum and minimum allowable range for 32 bit registers and will validate that the
;              user entered string does not contain non numeric ASCII characters. If the user enters invalid numbers or characters, 
;              the number is discarded and the user is presented with a message that an invalid entry has occurred and to enter 
;              a valid number. Loops for gathering user input are run in main per program specs. Parameters for macros are passed 
;              by reference. 

INCLUDE Irvine32.inc

;---------------------------------------------------------------------
;mGetString:    Displays prompt for number to user, gets memory address of userString, reads string into array at address,
;   counts number of characters in string to set ReadVal counter
;
;Preconditions: none
;
;Postconditions: ECX is modified with string length. userString is array with characters user entered.
;
;Receives:      [EBP + 24] =    userPrompt      
;               [EBP + 12] =    userString
;               [EBP + 36] =    MAX_STRING_LEN
;
;Returs: ECX as length of user string input, userString contains user entered string.
;---------------------------------------------------------------------

mGetString		MACRO	prompt, userString, charCount
  
  push		EAX
  push      EDX
  mov       EDX, prompt
  call      WriteString
  mov       EDX, userString
  mov       ECX, charCount
  
  call      ReadString
  mov       ECX, EAX
  pop       EDX
  pop       EAX
  
ENDM

;---------------------------------------------------------------------
; mDisplayString: displays string pass as parameter
;
; Precondition: none
;
; Postcondition: string is output to console
;
; Receives: offset address of message to be displayed. Offset varies depending on the procedure calling Macro. 
;
; Returns: none
;--------------------------------------------------------------------

mDisplayString	MACRO   outputString
  
  push      EDX
  mov       EDX, outputString
  call      WriteString
  pop       EDX

ENDM


  MAX_INTS =        10              ; Max number of integers accepted from user                     
  MAX_STRING_LEN =  20              ; Max string length buffer
  ASCII_VAL_LOW =   48              ; ASCII value for 0
  ASCII_VAL_HIGH =  57              ; ASCII value for 9
  PLUS_SIGN  =      43              ; ASCII value for plus sign
  NEG_SIGN  =       45              ; ASCII value for negative sign
  ASCII_SPACE =     32              ; ASCII value for space
  

.data

  progTitle		BYTE	"Designing Low Level I/O Procedures by Brandon Smith", 0
  qtyNumMsg		BYTE	"Please provide 10 signed decimal integers.", 0 
  numLimitMsg	BYTE	"Each number needs to fit within a 32 bit register. After you enter the raw numbers", 0
  displayMsg	BYTE	"I will display a list of the integers, their sum, and their average value", 0
  userPrompt	BYTE	"Please enter a signed number: ", 0
  goodbyeMsg	BYTE	"Thanks for trying this program. Goodbye!", 0
  invalidMsg    BYTE    "ERROR: Input is not a valid signed integer or is too high.", 0
  tryAgain      BYTE    "Please try again:", 0
  numsMsg       BYTE    "You entered the following numbers:", 0
  sumMsg        BYTE    "The sum of your numbers is: ", 0
  avgMsg        BYTE    "The truncated average of your numbers is: ", 0
  numbers       SDWORD  MAX_INTS  DUP(?)      ; array of user entered numbers
  userOutputNum BYTE    1   DUP(?)            ; holds single user entered number  
  stringLength  DWORD   0
  userString	SDWORD	MAX_STRING_LEN	DUP(?)
  spacer        BYTE    " ", 0
  spceComma     BYTE    ", ", 0
  negFlag       DWORD   0                   ; used as "sign bit" 
  sumNums       SDWORD  0                   ; holds integer sum of numbers
  avgNums       SDWORD  0                   ; holds integer average of numbers
  avgString     BYTE    1   DUP(?)          ; holds string average of numbers
  sumString     BYTE    1   DUP(?)          ; holds string sum of numbers
  qtyInts       DWORD   0
  maxValue      DWORD   2147483647          ; maximum allowed number
  minValue      DWORD   -2147483648         ; minimum allowed number



.code
main PROC

  ; display program introduction
  push		OFFSET		displayMsg
  push		OFFSET		numLimitMsg
  push		OFFSET		qtyNumMsg
  push		OFFSET		progTitle
  call		ProgStart

  ; set conditions for getting user input
  mov       ECX, MAX_INTS
  push      ECX
  push      EDI
  mov       EDI, OFFSET  numbers
  
  ; push variables onto stack, call ReadVal, place user number into array, loop for number of entries
_getNumbers:
  push      MAX_STRING_LEN
  push      maxValue
  push      minValue
  push      OFFSET  userPrompt
  push      OFFSET  invalidMsg
  push      OFFSET  stringLength
  push      OFFSET  userString
  push      OFFSET  negFlag
  call      ReadVal
  mov       [EDI], EDX
  add       EDI, 4              ; increment memory location 
  loop      _getNumbers
  call      CrLf
  pop       EDI
  pop       ECX

  ; display message to user and mov offset address into EDI
  mDisplayString    OFFSET  numsMsg
  call      CrLf
  push      ESI
  mov       ESI,    OFFSET  numbers

  ; iterate over numbers array, get value and call WriteVal
_printNums:
  lodsd
  push      MAX_INTS
  push      OFFSET  spceComma
  push      ASCII_VAL_LOW
  push      NEG_SIGN
  push      EAX
  push      OFFSET  userOutputNum
  call      WriteVal
  loop      _printNums          ; loop until all elements displayed
  pop       ESI                 ; restore ESI
  call      CrLf

  ; push quantity of user entered numbers, numbers array address, and sumNums address to stac, then call SumIntegers
  push      MAX_INTS
  push      OFFSET  numbers
  push      OFFSET  sumNums
  call      SumIntegers
  call      CrLf

  ; display sum message to user, push addresses, variables, and constants to stack, call WriteVal
  mDisplayString    OFFSET  sumMsg
  push      MAX_INTS
  push      OFFSET  spacer
  push      ASCII_VAL_LOW
  push      NEG_SIGN
  push      sumNums
  push      OFFSET  sumString
  call      WriteVal
  call      CrLf
  call      CrLf

  ; set value of qtyInts (quantity of integers), push variables and avgString to stack. Call Average
  mov       qtyInts,    LENGTHOF    numbers
  push      sumNums
  push      OFFSET      avgNums
  push      qtyInts
  call      Average

  ; display average message to user, push addresses, variables, and constants to stack. Call WriteVal
  mDisplayString    OFFSET  avgMsg
  push      MAX_INTS
  push      OFFSET  spacer
  push      ASCII_VAL_LOW
  push      NEG_SIGN
  push      avgNums
  push      OFFSET  avgString
  call      WriteVal
  call      CrLf
  call      CrLf

  ; push goodbyeMsg address offset to stack, call goodBye
  push		OFFSET		goodbyeMsg
  call		goodBye

	Invoke ExitProcess,0	; exit to operating system
main ENDP

;-----------------------------------------------------------------------
; ProgStart: display program intro to the user
;
; Preconditions: Introduction strings are initialized and have null terminating 0
;
; Postconditions: none
;
; Receives: [EBP + 8] = progTitle       [EBP + 12] = qtyNumMsg
;           [EBP + 16] = numLimitMsg    [EBP + 20] = displayMsg
;
; Returns: none
;----------------------------------------------------------------------

ProgStart	PROC
  
  push		EBP
  mov		EBP, ESP
  push		EDX
  mov		EDX, [EBP + 8]
  call		WriteString
  call		CrLf
  call		CrLf
  mov		EDX, [EBP + 12]
  call		WriteString
  call		CrLf
  mov		EDX, [EBP + 16]
  call		WriteString
  call		CrLf
  mov		EDX, [EBP + 20]
  call		WriteString
  call		CrLf

  pop		EDX
  pop		EBP
  ret		16
  
ProgStart	ENDP

;--------------------------------------------------------------------
; ReadVal: Calls mGetString, validates input is integer, checks if string input is negative or positive, 
;       sets appropriate sign, converts string to integer using ASCII conversion algorithm, returns the 
;       integer back to main for adding to numbers array.
;
; Preconditions: userPrompt and invalidMsg are strings with null terminating 0
;
; Postconditions: user entered integer contained in EDX register
; 
; Receives: [EBP + 08] = negFlag         [EBP + 12] = userString
;           [EBP + 16] = stringLength   [EBP + 20] = invalidMsg
;           [EBP + 24] = userPrompt     [EB{ + 28] = minValue
;           [EBP + 32] = maxValue       [EBP + 36] = MAX_STRING_LEN
;
; Returns: EDX register (to add user number to array)
;--------------------------------------------------------------------

ReadVal		PROC

  push      EBP
  mov       EBP, ESP
  push      ESI
  push      EAX
  push      EBX
  push      ECX
  mov       EDX, 0          ; set accumulator to 0

  ; prompts user to enter initial number or another number if not valid
_tryAgain:
  mGetString  [EBP + 24], [EBP + 12 ], [EBP + 36]
  mov       ESI, [EBP + 12]
  xor       EBX, EBX
  mov       [EBP + 8], EBX

_iterateString:

 ; checks first character for positive or negative sign
_isNegative?:
  
  lodsb
  cmp       AL, NEG_SIGN            ; compare to ascii value of negative sign
  je        _setNeg
  cmp       AL, PLUS_SIGN           ; compare to ascii value of positive sign
  jne       _isValid?               ; neither postive nor negative, check if first char is valid input
  dec       ECX
  jmp       _nextChar

  ; checks that lower register is within range of 0 - 9 and not any other characters, check that number is less than 11 digits
_isValid?:
  
  cmp       ECX, 11
  JG        _notValid
  cmp       AL, ASCII_VAL_HIGH
  JG        _notValid
  cmp       AL, ASCII_VAL_LOW
  JL        _notValid
  jmp       _addNums

  ; checks that string is less than 11 characters, sets negFlag to 1 to indicate negative value
_setNeg:
  
  cmp       ECX, 11
  JG        _notValid
  push      EBX
  mov       EBX, 1
  mov       [EBP + 8], EBX
  pop       EBX
  dec       ECX

  ; clear flags, move char to AL, and point to next char in string
_nextChar:

  cld
  lodsb
  jmp       _isValid?

  ; display invalidMsg, reset accumulator and counter, loop to ask user for another value
_notValid:
  
  mDisplayString    [EBP + 20]
  call      CrLf
  mov       EDX, 0              ; reset accumulator
  mov       EAX, 0
  jmp       _tryAgain

  ; convert string number into integer
_addNums:
  
  mov       EBX, EDX            ; copy accumulated value 
  push      EAX                 
  push      EBX                 ; preserve previous accumulated value
  mov       EAX, EBX
  mov       EBX, 10             
  mul       EBX                 ; multiply by 10 to convert to integer
  mov       EDX, EAX
  pop       EBX
  pop       EAX
  sub       AL, ASCII_VAL_LOW   ; convert to int value
  movzx     EAX, AL             ; copy and zero extend from 16 bit to 32 bit
  add       EDX, EAX            ; add to accumulator (EDX)
  loop      _nextChar

  push      EBX
  mov       EBX, [EBP + 8]      ; move negative flag
  cmp       EBX, 1              ; check negative flag 
  pop       EBX
  je        _makeNegative

  mov       EBX, [EBP + 32]
  cmp       EDX, EBX          
  JA        _notValid           ; check overflow flag for out of range value
  
  
  jmp       _return

  ; negates accumulated value if negative flag is set to 1
_makeNegative:
  
  mov       EAX, EDX
  neg       EAX
  mov       EDX, EAX
  mov       EBX, [EBP + 28]
  cmp       EDX, EBX            ; check that negative number is within range
  JB        _notValid
 
 ; restore registers and return EDX
_return:
  pop       ECX
  pop       EBX
  pop       EAX
  pop       ESI
  pop       EBP
  ret       32

ReadVal		ENDP


;-------------------------------------------------------------------
; WriteVal: Converts number to ASCII string and then displays the number. Converts to ascii by continuously dividing
;       by ten until quotient is 0 and pushes each digit to the stack. Printing occurs by popping digits off the stack
;       1 by 1 and calling mDisplayString until a zero is encountered on the stack. Spaces and commas are printed
;       until the last user entered number is printed. 
;
; Preconditions: strings are initialized and have null terminating 0. 
;
; Postconditions: avgString, sumString, or userOutputNum will be modified
;
; Receives:     [EBP + 08] = a user output string offset address (may be avgString, sumString, or userOutputNum)          
;               [EBP + 12] = integer value sumNums or EAX              
;               [EBP + 16] = NEG_SIGN
;               [EBP + 20] = ASCII_VAL_LOW          
;               [EBP + 24] = offset address for spacer (can also be spceComma)
;               [EBP + 28] = MAX_INTS
;
; Returns: user output string that is received (avgString, sumString, or userOutputNum) will be modified with string
;       representation of average, sum, and user entered number respectively. 
;       
;--------------------------------------------------------------------

WriteVal	PROC

  push      EBP
  mov       EBP, ESP
  push      EDX
  push      ESI
  push      EDI
  push      EAX
  push      EBX
  push      ECX
  mov       EDI, [EBP + 8]          ; copy output string address to EDI
  mov       EAX, [EBP + 12]         ; copy integer value to EAX
  cmp       EAX, 0
  jge       _addZeroToStack         ; if positive, add zero to stack as "marker" for start of integer
  push      EAX
  mov       AL, [EBP + 16]          ; int is negative, so copy ASCII value for negative sign to AL
  stosb
  mDisplayString    [EBP + 8]       ; display negative sign
  dec       EDI
  pop       EAX
  neg       EAX

  ; used to signal the start and end of integer on stack
_addZeroToStack:
  push      0

  ; convert number to series of digits and push to stack
_convert:

  mov       EDX, 0
  mov       EBX, 10         ; divide by 10 until remainder = 0, then print number
  div       EBX
  mov       ECX, EDX
  add       ECX, [EBP + 20]
  push      ECX
  cmp       EAX, 0
  je        _printFromStack
  jmp       _convert

  ; pop each digit from stack and print with mDisplayString
_printFromStack:

  pop        EAX
  stosb
  mDisplayString    [EBP + 8]
  dec        EDI
  cmp        EAX, 0          ; if 0 popped from stack, stop print
  je         _stopPrint
  jmp        _printFromStack

_stopPrint:

  pop       ECX             ; restore ECX used to count characters
  cmp       ECX, 1          ; if last digit is printed, do not print comma
  jle       _noComma

  mov       EDX, [EBP + 24] ; copy spacer without comma for printing
  call      WriteString

_noComma:

  pop       EBX
  pop       EAX
  pop       EDI
  pop       ESI
  pop       EDX
  pop       EBP
  ret       20

WriteVal	ENDP

;------------------------------------------------------------------
; Average: use previously calculated sum and number of integers entered by user to 
;       calculate an average. Average is truncated to nearest whole number. 
;
; Preconditions: sumNums has been calculated and qtyInts is initialized with length of numbers array
;
; Postconditions: avgNums variable that contains average of numbers
;
; Receives:     [EBP + 08] = qtyInts            [EBP + 12] = offset address of avgNums
;               [EBP + 16] = sumNums
;
; Returns:      avgNums that contains average of numbers
;------------------------------------------------------------------

Average     PROC

  push      EBP
  mov       EBP, ESP
  push      EAX
  push      EBX
  push      EDX
  push      EDI
  mov       EBX, [EBP + 8]
  mov       EAX, [EBP + 16]
  mov       EDX, 0
  cdq
  idiv      EBX
  mov       EDI, [EBP + 12] 
  mov       [EDI], EAX

  pop       EDI
  pop       EDX
  pop       EBX
  pop       EAX
  pop       EBP
  ret       12


Average     ENDP

;---------------------------------------------------------------
; SumIntegers: calculates the sum of all user entered numbers and places into sumNums. Uses MAX_INTS as loop counter. 
;
; Preconditions: user number strings have been converted to integers and numbers array contains ints
;
; Postconditions: sumNums contains sum of user entered integers
;
; Receives:     [EBP + 08] = offset address of sumNums  [EBP + 12] = offset of numbers array
;               [EBP + 16] = MAX_INTS
;
; Returns: [EBP + 08] = sumNums now contains sum of user entered integers
;---------------------------------------------------------------

SumIntegers PROC
  
  push      EBP
  mov       EBP, ESP
  push      EAX
  push      EBX
  push      ECX
  push      ESI
  push      EDI
  mov       ESI, [EBP + 12]     ; offset of numbers array into ESI
  mov       ECX, [EBP + 16]     ; MAX_INTS copied to ECX as loop counter
  xor       EBX, EBX

  ; add elements in numbers array
_accumulate:
  lodsd
  add       EBX, EAX           ; accumulate in EBX
  ;add       ESI, 4
  loop      _accumulate
  mov       EDI, [EBP + 8]      ; address of sum
  mov       [EDI], EBX          ; move sum into memory location

  pop       EDI
  pop       ESI
  pop       ECX
  pop       EBX
  pop       EAX
  pop       EBP

  ret       12


SumIntegers ENDP

;------------------------------------------------------------------------------
; goodBye: displays goodbye message to user after program completes
;
; Preconditions: goodbyeMsg is string with null terminating 0
;
; Postconditions: none
;
; Receives: [EBP + 08] = goodbyeMsg
;
; Returns: none
;------------------------------------------------------------------------------

goodBye		PROC
  
  push		EBP
  mov		EBP, ESP
  push		EDX
  mov		EDX, [EBP + 8]
  call		WriteString
  call		CrLf
  
  pop		EDX
  pop		EBP
  ret       4

goodBye		ENDP


END main