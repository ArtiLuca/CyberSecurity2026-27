# Decryption for Larry's DES-based algorithm 

# S-Boxes given by Larry, as 2x8 matrices containing 3-bit values
S1_box = [ 
    [[1, 0, 1], [0, 1, 0], [0, 0, 1], [1, 1, 0], [0, 1, 1], [1, 0, 0], [1, 1, 1], [0, 0, 0]], 
    [[0, 0, 1], [1, 0, 0], [1, 1, 0], [0, 1, 0], [0, 0, 0], [1, 1, 1], [1, 0, 1], [0, 1, 1]] 
]

S2_box = [ 
    [[1, 0, 0], [0, 0, 0], [1, 1, 0], [1, 0, 1], [1, 1, 1], [0, 0, 1], [0, 1, 1], [0, 1, 0]], 
    [[1, 0, 1], [0, 1, 1], [0, 0, 0], [1, 1, 1], [1, 1, 0], [0, 1, 0], [0, 0, 1], [1, 0, 0]] 
]


# Steps 1-2: Initial setup

# Binary Ciphertext given by Larry
ciphertext_input = "01100101 00100010 10001100 01011000 00010001 10000101"
ciphertext = "".join(ciphertext_input.split())

# Split ciphertext into 12-bit blocks
blocks = []
for i in range(0, len(ciphertext), 12):
    chunk = ciphertext[i:i+12]
    block = []
    for char in chunk:
        digit = int(char)
        block.append(digit)

    blocks.append(block)  

# Key given by Larry in binary
key_larry = "01001101 01110101"
key_larry = "".join(key_larry.split())

# Turn Larry's key into list 
key = []
for kl in key_larry:
    k = int(kl)
    key.append(k)


# Setup output plaintext and variables
output_plaintext = ""
R = 2
N = len(blocks)

# Step 3: For each block i<N
for i in range(N):

    # Step 5: Split current block into left/right halves (before Step 4 as to not overwrite previous round' results)
    current_block = blocks[i]
    half = len(current_block) // 2
    Lr = current_block[:half]
    Rr = current_block[half:]

    # Step 4: For each block, as long as r < R 
    for r in range(R):

        # Step 6: Expand left half by re-mapping using 0-indexing: 0 1 2 3 4 5 -> 0 1 3 2 3 2 4 5
        Lr_expanded = [ Lr[0], Lr[1], Lr[3], Lr[2], Lr[3], Lr[2], Lr[4], Lr[5] ]


        # Step 7: Perform XOR of expanded left half with 8 bits of the key.
        # I need to reverse the order of the round-key windows, so instead of indexing from left-to-right;        
        # For decryption I must go right-to-left; for simplicity, first I take the 8 bits from the key
        reversed_index = (i*2) + (1-r)

        key_part = []
        for k in range(8):
            # modulo operator to safely wrap to beginning if needed
            index = (reversed_index + k) % len(key)
            key_part.append(key[index])

        # ... then I perform the XOR operation
        xor_result = []
        for j in range(8):
            xor_result.append(Lr_expanded[j] ^ key_part[j])

        # Step 8: Split XOR result into 4-bit S1 and S2
        S1 = [] 
        for s in range(4):
            S1.append(xor_result[s])
        S2 = []
        for s in range(4,8):
            S2.append(xor_result[s])     

        # Step 9: Use S1 and S2 to index S-boxes given by Larry
        # row = first bit
        # col = decimal conversion of other 3 bits

        row1 = S1[0]
        col1 = (S1[1] * 4) + (S1[2] * 2) + (S1[3] * 1)
        s1 = S1_box[row1][col1]

        row2 = S2[0]
        col2 = (S2[1] * 4) + (S2[2] * 2) + (S2[3] * 1)
        s2 = S2_box[row2][col2]
        
        # Step 10: Concatenate s1 and s2 into single 6-bit value sbox
        sbox = []
        for bit in s1: sbox.append(bit)
        for bit in s2: sbox.append(bit)
         
        
        # Step 11-13: inverse operation for next round

        # use current Lr as the next Rr 
        next_Rr = Lr 

        # perform XOR between current Rr and sbox to then use as next Lr
        next_Lr = []
        for j in range(6): 
            next_Lr.append(Rr[j] ^ sbox[j])

        Rr = next_Rr
        Lr = next_Lr
        # r is incremented, and moves to next round    

    # Extra step once out of inner-loop
    # Concatenate both Lr and Rr as strings 
    output_chunk = []
    for bit in Lr:
        output_chunk.append(str(bit))
    for bit in Rr:
        output_chunk.append(str(bit)) 

    # cleanup, and append to final output plaintext
    output_plaintext += "".join(output_chunk)      
         

# Once out of outer-loop, concatenate all blocks to obtain output ciphertext, then convert to ASCII
output_message = []
for i in range(0, len(output_plaintext), 8):

    chunk = output_plaintext[i:i+8]
    number = int(chunk, 2)
    char = chr(number)
    output_message.append(char)

# ... and wrap around requested wording from Larry
final_message = "".join(output_message).strip()
print(f"Gigem{{{final_message}}}")    

