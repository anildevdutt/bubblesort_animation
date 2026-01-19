from manim import *

class BubbleSort(Scene):
    def construct(self):
        arr = [4,8,1,9,6,3,7,2,5]
        arrGrid = [Square(side_length=1.5) for _ in range(len(arr))]
        arrGridNum = [Integer(arr[i], font_size=86).move_to(arrGrid[i]) for i in range(len(arr))]
        gridVG = VGroup()
        for i in range(len(arr)):
            cell = VGroup(*[arrGrid[i], arrGridNum[i]])
            gridVG.add(cell)
        title = Text("Bubble Sort", font_size=128)
        self.add(title)
        self.play(title.animate.shift(UP*8))
        gridVG.arrange(buff=0)
        self.add_sound("writing.wav")
        self.play(Write(gridVG), run_time=1.5)
        swaps = 0
        hs = Rectangle(height=1.5, width=3, stroke_width=16, color=PINK).align_to(gridVG[0], UL)
        for i in range(len(arr)-1):
            swapped = False
            for j in range(len(arr)-1-i):
                self.add_sound("slide.wav")
                self.play(hs.animate.align_to(gridVG[j], UL), run_time=0.5)
                hs.set_fill(RED, 0.4)
                gridVG[j+1].submobjects[1].set_color(WHITE, 1)
                if arr[j]> arr[j+1]:
                    swapped = True
                    swaps += 1
                    tmp = arr[j]
                    arr[j] = arr[j+1]
                    arr[j+1] = tmp
                    self.add_sound("swap.wav")
                    self.play(Swap(gridVG[j], gridVG[j+1]), run_time=0.2)
                    tmp = gridVG[j]
                    gridVG[j] = gridVG[j+1]
                    gridVG[j+1] = tmp
                hs.set_fill(RED, 0)
            self.add_sound("sorted.mp3")
            gridVG[len(arr)-1-i].submobjects[0].set_fill(GREEN, 0.25)
            gridVG[len(arr)-1-i].submobjects[1].set_color(WHITE, 1)
        print(swaps)
        gridVG[0].submobjects[0].set_fill(GREEN, 0.25)
        gridVG[0].submobjects[1].set_color(WHITE, 1)
        self.wait(0.2)
        self.play(Unwrite(gridVG), run_time=1)
        self.remove(hs)
        self.play(title.animate.shift(DOWN*8))
        self.wait(1)


def main():
    print("Hello from bubblesort!")


if __name__ == "__main__":
    main()
